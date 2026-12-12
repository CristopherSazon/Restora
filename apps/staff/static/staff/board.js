(function () {
  const token = document.querySelector("[name=csrfmiddlewaretoken]").value;
  let dragging = false;

  document.querySelectorAll(".ticket").forEach(function (ticket) {
    ticket.addEventListener("dragstart", function (event) {
      dragging = true;
      event.dataTransfer.setData("text/plain", ticket.dataset.order);
      event.dataTransfer.effectAllowed = "move";
    });
    ticket.addEventListener("dragend", function () {
      dragging = false;
    });
  });

  document.querySelectorAll(".column").forEach(function (column) {
    column.addEventListener("dragover", function (event) {
      event.preventDefault();
      column.classList.add("is-over");
    });
    column.addEventListener("dragleave", function () {
      column.classList.remove("is-over");
    });
    column.addEventListener("drop", function (event) {
      event.preventDefault();
      column.classList.remove("is-over");
      dragging = false;
      const id = event.dataTransfer.getData("text/plain");
      const ticket = document.querySelector('[data-order="' + id + '"]');
      if (!ticket) {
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
        column.querySelector(".column-cards").appendChild(ticket);
        refreshColumns();
      });
    });
  });

  document.querySelectorAll(".ticket-action").forEach(function (button) {
    button.addEventListener("click", function () {
      const ticket = button.closest(".ticket");
      const data = new FormData();
      data.append("status", button.dataset.status);
      fetch("/staff/orders/" + ticket.dataset.order + "/", {
        method: "POST",
        headers: { "X-CSRFToken": token },
        body: data,
      }).then(function (response) {
        if (response.ok) {
          window.location.reload();
        }
      });
    });
  });

  document.querySelectorAll("select.table-status").forEach(function (select) {
    select.dataset.current = select.value;
    select.addEventListener("change", function () {
      const data = new FormData();
      data.append("status", select.value);
      fetch("/staff/tables/" + select.dataset.table + "/", {
        method: "POST",
        headers: { "X-CSRFToken": token },
        body: data,
      }).then(function (response) {
        if (response.ok) {
          window.location.reload();
          return;
        }
        select.value = select.dataset.current;
      });
    });
  });

  const paymentSheet = document.getElementById("payment-sheet");
  const paymentBody = document.getElementById("payment-sheet-body");
  function closePayment() {
    if (!paymentSheet) {
      return;
    }
    paymentSheet.hidden = true;
    paymentBody.replaceChildren();
  }
  document.querySelectorAll(".show-order").forEach(function (button) {
    button.addEventListener("click", function () {
      const detail = document.getElementById("order-detail-" + button.dataset.table);
      if (!detail) {
        return;
      }
      paymentBody.replaceChildren(detail.content.cloneNode(true));
      paymentSheet.hidden = false;
    });
  });
  const closePaymentButton = document.getElementById("close-payment");
  if (closePaymentButton) {
    closePaymentButton.addEventListener("click", closePayment);
  }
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

  const historyButton = document.querySelector(".show-history");
  if (historyButton) {
    historyButton.addEventListener("click", function () {
      const open = document.body.classList.toggle("show-history");
      historyButton.setAttribute("aria-pressed", open ? "true" : "false");
      historyButton.textContent = open ? "Hide history" : "Show history";
    });
  }

  function refreshColumns() {
    document.querySelectorAll(".column").forEach(function (column) {
      const count = column.querySelectorAll(".ticket").length;
      column.querySelector(".column-count").textContent = String(count);
      column.querySelector(".column-empty").hidden = count !== 0;
    });
  }

  setInterval(function () {
    if (!dragging) {
      window.location.reload();
    }
  }, 10000);
})();
