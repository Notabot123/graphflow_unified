// frontend/nodes.js
let editor;
let blockMeta = {};

// Optional per-block event handlers
const blockHandlers = {
  plot_preview: {
    refresh: (nodeId, nodeEl, nodeData) => {
      console.log(`🔄 Refresh clicked for node ${nodeId}`, nodeData);

      const canvas = nodeEl.querySelector("canvas");
      if (canvas) {
        const ctx = canvas.getContext("2d");
        ctx.fillStyle = `hsl(${Math.random() * 360}, 70%, 60%)`;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
      }
    },
  },
};

// -------------------------------------------------------------
// Helpers
// -------------------------------------------------------------
function getNodeElement(nodeId) {
  return document.querySelector(`#node-${nodeId}`);
}

function renderNodeHTML(def) {
  if (def.html) return def.html;
  if (def.ui?.html) return def.ui.html;

  const label = def.label || def.name || "Node";
  const fields = def.fields || def.ui?.fields || [];

  let html = `<div class="node-title">${label}</div>`;

  fields.forEach((field) => {
    const type = field.type || "text";
    const name = field.name;
    const value = field.default || "";
    const label = field.label || name;

    if (type === "text") {
      html += `
        <div class="field">
          <label>${label}</label>
          <input df-name="${name}" type="text" value="${value}" />
        </div>`;
    } else if (type === "select") {
      html += `
        <div class="field">
          <label>${label}</label>
          <select df-name="${name}">
            ${(field.options || [])
              .map(
                (opt) =>
                  `<option value="${opt}" ${
                    opt === value ? "selected" : ""
                  }>${opt}</option>`
              )
              .join("")}
          </select>
        </div>`;
    } else {
      html += `<div>⚠️ Unsupported field type: ${type}</div>`;
    }
  });

  return html;
}

// -------------------------------------------------------------
// Load blocks from backend
// -------------------------------------------------------------
async function loadBlocks() {
  try {
    const res = await fetch("/api/nodes");
    const data = await res.json();

    blockMeta = {};

    // Iterate over object keys, because backend returns a plain object
    Object.entries(data).forEach(([name, n]) => {
      blockMeta[name] = {
        label: n.label || n.name || name,
        category: n.category || "General",
        html: n.html || n.ui?.html || "",
        fields: n.fields || n.ui?.fields || [],
        ui: n.ui || {},
      };
    });

    console.log("Normalized blockMeta:", blockMeta);

    // Populate sidebar
    const container = document.getElementById("blocks");
    container.innerHTML = "";

    Object.entries(blockMeta).forEach(([name, def]) => {
      const card = document.createElement("div");
      card.className = "block-card";
      card.draggable = true;

      card.innerHTML = `
        <strong>${def.label || name}</strong>
        <div style="font-size:12px;color:#666">${def.category || ""}</div>
      `;

      card.addEventListener("dragstart", (ev) => {
        ev.dataTransfer.setData("block-name", name);
      });

      container.appendChild(card);
    });
  } catch (err) {
    console.error("Failed to load block meta:", err);
    document.getElementById("blocks").innerText =
      "Failed to load blocks (is the backend running?)";
  }
}


// -------------------------------------------------------------
// Input & event bindings
// -------------------------------------------------------------
function attachInputHandlers(nodeId) {
  const el = getNodeElement(nodeId);
  if (!el) return;

  el.querySelectorAll("[df-name]").forEach((input) => {
    input.addEventListener("change", (e) => {
      const field = e.target.getAttribute("df-name");
      const value = e.target.value;
      const node = editor.getNodeFromId(nodeId);
      node.data[field] = value;
      console.log(`Node ${nodeId} field '${field}' →`, value);
    });
  });
}

function attachEventHandlers(nodeId, blockName) {
  const el = getNodeElement(nodeId);
  if (!el) return;
  const handlers = blockHandlers[blockName] || {};

  el.querySelectorAll("[df-event]").forEach((elem) => {
    const evtName = elem.getAttribute("df-event");
    if (handlers[evtName]) {
      elem.addEventListener("click", () =>
        handlers[evtName](nodeId, el, editor.getNodeFromId(nodeId).data)
      );
    } else {
      elem.addEventListener("click", () =>
        console.warn(`No handler for df-event="${evtName}" on block ${blockName}`)
      );
    }
  });
}

// -------------------------------------------------------------
// Initialize Drawflow
// -------------------------------------------------------------
function initDrawflow() {
  const container = document.getElementById("drawflow");
  editor = new Drawflow(container);
  editor.start();
  window.editor = editor;

  container.addEventListener("dragover", (e) => e.preventDefault());
  container.addEventListener("drop", (e) => {
    e.preventDefault();
    const name = e.dataTransfer.getData("block-name");
    if (!name) return;
    const def = blockMeta[name];
    if (!def) return;

    const rect = container.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    const html = renderNodeHTML(def);
    const nodeId = editor.addNode(name, 1, 1, x, y, name, {}, html);

    attachInputHandlers(nodeId);
    attachEventHandlers(nodeId, name);
  });
}

// -------------------------------------------------------------
window.addEventListener("load", async () => {
  await loadBlocks();
  initDrawflow();
});
