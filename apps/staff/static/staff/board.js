(function () {
  const token = document.querySelector("[name=csrfmiddlewaretoken]").value;
  const lookOnly = document.body.dataset.readonly === "true";
  const paymentSheet = document.getElementById("payment-sheet");
  const paymentBody = document.getElementById("payment-sheet-body");
  let dragging = false;
  let suppressClick = false;
  let refreshing = false;
  let openSheetId = "";

  function openOrder(id) {
    const detail = document.getElementById("order-sheet-" + id) || document.getElementById("order-detail-" + id);
    if (!detail || !paymentSheet || !paymentBody) {
      closePayment();
      return;
    }
    paymentBody.replaceChildren(detail.content.cloneNode(true));
    paymentSheet.hidden = false;
    openSheetId = id;
  }

  function closePayment() {
    if (!paymentSheet) {
      return;
    }
    paymentSheet.hidden = true;
    paymentBody.replaceChildren();
    openSheetId = "";
  }

  function busy() {
    const active = document.activeElement;
    return dragging || (active && active.matches && active.matches("select.table-status"));
  }

  function replaceRegion(id, doc) {
    const next = doc.getElementById(id);
    const current = document.getElementById(id);
    if (!next || !current) {
      return false;
    }
    current.replaceWith(document.importNode(next, true));
    return true;
  }

  function refreshBoard(force) {
    if (refreshing || (!force && busy())) {
      return Promise.resolve();
    }
    refreshing = true;
    return fetch("/staff/", { headers: { Accept: "text/html" }, cache: "no-store" })
      .then(function (response) {
        if (!response.ok) {
          throw new Error("The board could not be refreshed.");
        }
        return response.text();
      })
      .then(function (html) {
        const doc = new DOMParser().parseFromString(html, "text/html");
        if (!doc.getElementById("kitchen-board")) {
          window.location.reload();
          return;
        }
        replaceRegion("floor-brief", doc);
        replaceRegion("day-report", doc);
        replaceRegion("status-totals", doc);
        replaceRegion("table-list", doc);
        replaceRegion("kitchen-board", doc);
        replaceRegion("active-count", doc);
        if (openSheetId && !paymentSheet.hidden) {
          openOrder(openSheetId);
        }
      })
      .finally(function () {
        refreshing = false;
      });
  }

  document.addEventListener("dragstart", function (event) {
    if (lookOnly) {
      return;
    }
    const ticket = event.target.closest(".ticket");
    if (!ticket) {
      return;
    }
    dragging = true;
    suppressClick = true;
    event.dataTransfer.setData("text/plain", ticket.dataset.order);
    event.dataTransfer.effectAllowed = "move";
  });

  document.addEventListener("dragend", function (event) {
    if (!event.target.closest(".ticket")) {
      return;
    }
    dragging = false;
    window.setTimeout(function () {
      suppressClick = false;
    }, 0);
  });

  document.addEventListener("dragover", function (event) {
    const column = event.target.closest(".column");
    if (!column) {
      return;
    }
    event.preventDefault();
    column.classList.add("is-over");
  });

  document.addEventListener("dragleave", function (event) {
    const column = event.target.closest(".column");
    if (!column || column.contains(event.relatedTarget)) {
      return;
    }
    column.classList.remove("is-over");
  });

  document.addEventListener("drop", function (event) {
    if (lookOnly) {
      return;
    }
    const column = event.target.closest(".column");
    if (!column) {
      return;
    }
    event.preventDefault();
    column.classList.remove("is-over");
    dragging = false;
    const id = event.dataTransfer.getData("text/plain");
    if (!id) {
      return;
    }
    const data = new FormData();
    data.append("status", column.dataset.status);
    fetch("/staff/orders/" + id + "/", {
      method: "POST",
      headers: { "X-CSRFToken": token },
      body: data,
    }).then(function (response) {
      if (!response.ok) {
        throw new Error("The order could not be moved.");
      }
      refreshBoard(true);
    });
  });

  document.addEventListener("click", function (event) {
    const action = event.target.closest(".ticket-action");
    if (action && !lookOnly) {
      const ticket = action.closest(".ticket");
      const data = new FormData();
      data.append("status", action.dataset.status);
      fetch("/staff/orders/" + ticket.dataset.order + "/", {
        method: "POST",
        headers: { "X-CSRFToken": token },
        body: data,
      }).then(function (response) {
        if (response.ok) {
          refreshBoard(true);
        }
      });
      return;
    }

    const show = event.target.closest(".show-order");
    if (show) {
      openOrder(show.dataset.table);
      return;
    }

    const paid = event.target.closest(".mark-paid");
    if (paid && !lookOnly) {
      paid.disabled = true;
      fetch("/staff/orders/" + paid.dataset.order + "/paid/", {
        method: "POST",
        headers: { "X-CSRFToken": token },
      }).then(function (response) {
        if (response.ok) {
          refreshBoard(true);
          return;
        }
        paid.disabled = false;
      });
      return;
    }

    if (event.target.closest("#close-payment")) {
      closePayment();
      return;
    }

    const ticket = event.target.closest(".ticket");
    if (ticket && !suppressClick) {
      openOrder(ticket.dataset.order);
    }
  });

  document.addEventListener("focusin", function (event) {
    const select = event.target.closest("select.table-status");
    if (select) {
      select.dataset.current = select.value;
    }
  });

  document.addEventListener("change", function (event) {
    const select = event.target.closest("select.table-status");
    if (!select || lookOnly) {
      return;
    }
    const data = new FormData();
    data.append("status", select.value);
    fetch("/staff/tables/" + select.dataset.table + "/", {
      method: "POST",
      headers: { "X-CSRFToken": token },
      body: data,
    }).then(function (response) {
      if (response.ok) {
        select.dataset.current = select.value;
        refreshBoard(true);
        return;
      }
      select.value = select.dataset.current;
    });
  });

  if (paymentSheet) {
    paymentSheet.addEventListener("click", function (event) {
      if (event.target === paymentSheet) {
        closePayment();
      }
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !paymentSheet.hidden) {
        closePayment();
      }
    });
  }

  setInterval(refreshBoard, 10000);
})();
