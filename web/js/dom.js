/* Tiny DOM helper — no framework (specs/05-workflow-and-ai-brief.md). */

export function el(tag, props = {}, children = []) {
  const e = document.createElement(tag);
  Object.entries(props).forEach(([k, v]) => {
    if (k === "className") e.className = v;
    else if (k === "text") e.textContent = v;
    else if (k === "html") e.innerHTML = v;
    else if (k.startsWith("on") && typeof v === "function") e.addEventListener(k.slice(2).toLowerCase(), v);
    else e.setAttribute(k, v);
  });
  children.forEach(c => (c instanceof Node ? e.appendChild(c) : e.appendChild(document.createTextNode(String(c)))));
  return e;
}

export function $ (sel, root = document) { return root.querySelector(sel); }
