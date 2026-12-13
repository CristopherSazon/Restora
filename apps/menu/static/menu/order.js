(function () {
  const cards = Array.from(document.querySelectorAll(".card"));
  const filters = Array.from(document.querySelectorAll(".filter"));
  const heading = document.getElementById("menu-heading");
  const count = document.getElementById("menu-count");
  const region = document.getElementById("menu-scroll");
  const emptyMenu = document.getElementById("menu-empty");
  const openButton = document.getElementById("open-order");
  const closeButton = document.getElementById("close-order");
  const exploreButton = document.getElementById("explore-menu");
  const layer = document.getElementById("order-layer");
  const lines = document.getElementById("order-lines");
  const emptyOrder = document.getElementById("order-empty");
  const foot = document.getElementById("order-foot");
  const subtotal = document.getElementById("order-subtotal");
  const badge = document.getElementById("order-count");
  const viewBar = document.getElementById("view-order");
  const viewLabel = document.getElementById("view-order-label");
  const viewTotal = document.getElementById("view-order-total");

  const quantities = {};
  let panelOpen = false;

  function money(amount) {
    return "$" + amount.toFixed(2);
  }

  function itemCount() {
    return Object.values(quantities).reduce(function (sum, qty) {
      return sum + qty;
    }, 0);
  }

  function orderTotal() {
    return cards.reduce(function (sum, card) {
      const qty = quantities[card.dataset.name] || 0;
      return sum + qty * Number(card.dataset.price);
    }, 0);
  }

  function setQuantity(name, next) {
    if (next <= 0) {
      delete quantities[name];
    } else {
      quantities[name] = next;
    }
    renderOrder();
  }

  function renderOrder() {
    const totalQty = itemCount();
    const total = orderTotal();
    const label = totalQty === 1 ? "1 item" : totalQty + " items";
    openButton.setAttribute("aria-label", "Open your order, " + label);
    badge.hidden = totalQty === 0;
    badge.textContent = String(totalQty);

    const chosen = cards.filter(function (card) {
      return quantities[card.dataset.name];
    });
    emptyOrder.hidden = chosen.length > 0;
    foot.hidden = chosen.length === 0;
    subtotal.textContent = money(total);
    lines.replaceChildren();

    chosen.forEach(function (card) {
      const name = card.dataset.name;
      const qty = quantities[name];
      const row = document.createElement("div");
      row.className = "order-line";
      row.innerHTML =
        '<img alt="" src="' + card.dataset.photo + '">' +
        '<div><p class="line-name"></p><p class="line-price"></p></div>' +
        '<div class="stepper">' +
        '<button type="button" data-step="-1"></button>' +
        '<span></span>' +
        '<button type="button" data-step="1"></button>' +
        "</div>";
      row.querySelector(".line-name").textContent = name;
      row.querySelector(".line-price").textContent = money(Number(card.dataset.price));
      const buttons = row.querySelectorAll("button");
      buttons[0].setAttribute("aria-label", "Remove one " + name);
      buttons[0].textContent = "–";
      buttons[1].setAttribute("aria-label", "Add one " + name);
      buttons[1].textContent = "+";
      row.querySelector("span").textContent = String(qty);
      buttons.forEach(function (button) {
        button.addEventListener("click", function () {
          setQuantity(name, (quantities[name] || 0) + Number(button.dataset.step));
        });
      });
      lines.appendChild(row);
    });

    const placeButton = document.getElementById("place-order");
    if (placeButton) {
      placeButton.disabled = totalQty === 0;
    }

    const showBar = totalQty > 0 && !panelOpen;
    viewBar.hidden = !showBar;
    region.classList.toggle("has-order-bar", showBar);
    viewLabel.textContent = "View your order (" + totalQty + ")";
    viewTotal.textContent = money(total);
  }

  function setPanel(open) {
    panelOpen = open;
    layer.hidden = !open;
    document.body.classList.toggle("order-open", open);
    renderOrder();
    if (open) {
      setAskOpen(false);
      closeButton.focus();
    }
  }

  function applyFilter(category) {
    let visible = 0;
    cards.forEach(function (card) {
      const show = category === "All items" || card.dataset.category === category;
      card.hidden = !show;
      if (show) {
        visible += 1;
      }
    });
    heading.textContent = category;
    count.textContent = visible === 1 ? "1 item" : visible + " items";
    region.setAttribute("aria-label", category + " menu items");
    emptyMenu.hidden = visible !== 0;
    region.scrollTop = 0;
    filters.forEach(function (button) {
      const selected = button.dataset.category === category;
      button.classList.toggle("is-selected", selected);
      button.setAttribute("aria-pressed", selected ? "true" : "false");
    });
  }

  filters.forEach(function (button) {
    button.addEventListener("click", function () {
      applyFilter(button.dataset.category);
    });
  });

  cards.forEach(function (card) {
    const add = card.querySelector(".add");
    if (!add) {
      return;
    }
    add.addEventListener("click", function () {
      const name = card.dataset.name;
      setQuantity(name, (quantities[name] || 0) + 1);
      if (document.body.dataset.canOrder === "true") {
        askMenu("", Number(card.dataset.id), true);
      }
    });
  });

  openButton.addEventListener("click", function () {
    setPanel(true);
  });
  viewBar.addEventListener("click", function () {
    setPanel(true);
  });
  closeButton.addEventListener("click", function () {
    setPanel(false);
  });
  exploreButton.addEventListener("click", function () {
    setPanel(false);
    document.getElementById("menu").scrollIntoView();
  });
  layer.addEventListener("click", function (event) {
    if (event.target === layer) {
      setPanel(false);
    }
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && panelOpen) {
      setPanel(false);
    }
  });

  const placeButton = document.getElementById("place-order");
  if (placeButton) {
    placeButton.addEventListener("click", function () {
      const items = cards
        .filter(function (card) { return quantities[card.dataset.name]; })
        .map(function (card) {
          return { id: Number(card.dataset.id), quantity: quantities[card.dataset.name] };
        });
      const token = document.querySelector("[name=csrfmiddlewaretoken]").value;
      placeButton.disabled = true;
      fetch("/orders/", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": token },
        body: JSON.stringify({ items: items }),
      }).then(function (response) {
        return response.json().then(function (payload) {
          if (!response.ok) {
            throw new Error(payload.error || "The order could not be placed.");
          }
          window.location = payload.url;
        });
      }).catch(function (error) {
        placeButton.disabled = false;
        document.querySelector(".order-note").textContent = error.message;
      });
    });
  }

  const askForm = document.getElementById("ask-menu");
  const askInput = document.getElementById("ask-input");
  const askLog = document.getElementById("ask-log");
  const askLaunchers = Array.from(document.querySelectorAll(".ask-launcher"));
  const askPanel = document.getElementById("ask-panel");
  const thread = [];
  function setAskOpen(open) {
    askPanel.hidden = !open;
    askLaunchers.forEach(function (launcher) {
      launcher.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  function visibleLauncher() {
    return askLaunchers.find(function (launcher) { return launcher.offsetParent; }) || askLaunchers[0];
  }
  if (askLaunchers.length && askPanel) {
    askLaunchers.forEach(function (launcher) {
      launcher.addEventListener("click", function () {
        const open = askPanel.hidden;
        setAskOpen(open);
        if (open) {
          askInput.focus();
        }
      });
    });
    askPanel.querySelector(".ask-close").addEventListener("click", function () {
      setAskOpen(false);
      visibleLauncher().focus();
    });
    askPanel.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        event.preventDefault();
        event.stopPropagation();
        setAskOpen(false);
        visibleLauncher().focus();
      }
    });
  }
  if (askForm) {
    askForm.addEventListener("submit", function (event) {
      event.preventDefault();
      askMenu(askInput.value, null, false);
    });
  }
  const budgetOption = document.getElementById("ask-budget");
  if (budgetOption) {
    budgetOption.addEventListener("click", function () {
      budgetOption.disabled = true;
      askMenu(budgetOption.textContent, null, false);
    });
  }
  const finishOption = document.getElementById("ask-finish");
  if (finishOption) {
    finishOption.addEventListener("click", function () {
      askMenu(finishOption.textContent, null, false);
    });
  }

  function askMenu(message, added, pairingOnly) {
    const text = String(message || "").trim();
    if (!pairingOnly && !text) {
      return;
    }
    const token = askForm.querySelector("[name=csrfmiddlewaretoken]").value;
    const button = askForm.querySelector("button[type=submit]");
    const history = thread.slice(-12);
    let pending = null;
    if (!pairingOnly) {
      guestBubble(text);
      thread.push({ role: "user", content: text });
      askInput.value = "";
      pending = serverBody("Looking at the menu…");
      button.disabled = true;
    }
    fetch("/menu/ask/", {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRFToken": token },
      body: JSON.stringify({ message: text, added: added, history: history, order: currentLines() }),
    }).then(function (response) {
      return response.json().then(function (payload) {
        if (!response.ok) {
          throw new Error(payload.error || "Ai Server could not answer that.");
        }
        showAnswer(payload, pairingOnly, pending);
      });
    }).catch(function (error) {
      if (pairingOnly) {
        return;
      }
      pending.replaceChildren();
      const reply = document.createElement("p");
      reply.textContent = error.message;
      pending.appendChild(reply);
    }).finally(function () {
      if (!pairingOnly) {
        button.disabled = false;
        askInput.focus();
      }
    });
  }

  function showAnswer(payload, pairingOnly, pending) {
    if (!pairingOnly && document.body.dataset.canOrder === "true") {
      (payload.add || []).forEach(function (line) {
        addToOrder(line.id, line.quantity);
      });
    }
    if (pairingOnly) {
      if (!payload.pairing) {
        return;
      }
      const body = serverBody("");
      body.appendChild(pairingRow(payload.pairing));
      thread.push({ role: "assistant", content: "Try " + payload.pairing.name });
      return;
    }
    pending.replaceChildren();
    const addedIds = {};
    (payload.add || []).forEach(function (line) {
      addedIds[Number(line.id)] = true;
    });
    if (payload.reply) {
      const reply = document.createElement("p");
      reply.textContent = payload.reply;
      pending.appendChild(reply);
      thread.push({ role: "assistant", content: payload.reply });
    }
    (payload.picks || []).forEach(function (pick) {
      pending.appendChild(pickRow(pick, addedIds[Number(pick.id)]));
    });
    if (payload.pairing) {
      pending.appendChild(pairingRow(payload.pairing));
    }
    askLog.scrollTop = askLog.scrollHeight;
  }

  function guestBubble(text) {
    const article = document.createElement("article");
    article.className = "ask-message is-guest";
    const reply = document.createElement("p");
    reply.textContent = text;
    article.appendChild(reply);
    askLog.appendChild(article);
    askLog.scrollTop = askLog.scrollHeight;
  }

  function serverBody(text) {
    const article = document.createElement("article");
    article.className = "ask-message is-server";
    const who = document.createElement("p");
    who.className = "ask-who";
    who.textContent = "Ai Server";
    const body = document.createElement("div");
    if (text) {
      const reply = document.createElement("p");
      reply.textContent = text;
      body.appendChild(reply);
    }
    article.appendChild(who);
    article.appendChild(body);
    askLog.appendChild(article);
    askLog.scrollTop = askLog.scrollHeight;
    return body;
  }

  function pairingRow(pick) {
    const row = pickRow(pick);
    row.querySelector("strong").textContent = "Try " + pick.name + " · $" + pick.price;
    return row;
  }

  function currentLines() {
    return cards
      .filter(function (card) { return quantities[card.dataset.name]; })
      .map(function (card) {
        return { id: Number(card.dataset.id), quantity: quantities[card.dataset.name] };
      });
  }

  function pickRow(pick, already) {
    const row = document.createElement("div");
    row.className = "ask-pick";
    const copy = document.createElement("p");
    const name = document.createElement("strong");
    name.textContent = pick.name + " · $" + pick.price;
    copy.appendChild(name);
    if (pick.reason) {
      copy.appendChild(document.createTextNode(" " + pick.reason));
    }
    row.appendChild(copy);
    if (!already && document.body.dataset.canAdd === "true") {
      const quantity = Number(pick.quantity) || 1;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "ask-add";
      button.textContent = quantity > 1 ? "Add " + quantity : "Add";
      button.addEventListener("click", function () {
        addToOrder(pick.id, quantity);
        button.textContent = "Added";
        button.disabled = true;
      });
      row.appendChild(button);
    }
    return row;
  }

  function addToOrder(id, quantity) {
    const card = cards.find(function (item) { return Number(item.dataset.id) === Number(id); });
    if (!card) {
      return;
    }
    setQuantity(card.dataset.name, (quantities[card.dataset.name] || 0) + quantity);
  }

  const scanButton = document.getElementById("scan-menu");
  const scanLayer = document.getElementById("scan-layer");
  const scanCode = document.getElementById("scan-code");
  if (scanButton && scanLayer && scanCode && typeof qrcode === "function") {
    const code = qrcode(0, "M");
    code.addData(scanCode.dataset.url);
    code.make();
    scanCode.innerHTML = code.createSvgTag({ cellSize: 4, margin: 8, scalable: true, alt: "QR code for this table" });
    scanButton.addEventListener("click", function () {
      scanLayer.hidden = false;
    });
    document.getElementById("close-scan").addEventListener("click", function () {
      scanLayer.hidden = true;
    });
    scanLayer.addEventListener("click", function (event) {
      if (event.target === scanLayer) {
        scanLayer.hidden = true;
      }
    });
  }
})();
