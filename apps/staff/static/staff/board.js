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
