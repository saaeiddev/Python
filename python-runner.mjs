import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";

const INDEX_URL = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";
let runtimePromise;

function getRuntime() {
  if (!runtimePromise) runtimePromise = loadPyodide({ indexURL: INDEX_URL });
  return runtimePromise;
}

self.addEventListener("message", async (event) => {
  const { id, code } = event.data || {};
  if (!id || typeof code !== "string") return;

  try {
    self.postMessage({ id, type: "status", stage: "loading", text: "Loading Python 3.14 WebAssembly runtime…" });
    const pyodide = await getRuntime();

    self.postMessage({ id, type: "status", stage: "packages", text: "Checking and loading supported imports…" });
    await pyodide.loadPackagesFromImports(code);

    pyodide.setStdout({ batched: (text) => self.postMessage({ id, type: "stdout", text }) });
    pyodide.setStderr({ batched: (text) => self.postMessage({ id, type: "stderr", text }) });
    pyodide.setStdin({ error: true });

    // Keep Python execution away from browser DOM / worker bridge modules.
    pyodide.runPython(`
import builtins as _builtins
_original_import = _builtins.__import__
_blocked_modules = {"js", "pyodide", "subprocess", "socket", "ssl", "ftplib", "multiprocessing"}
def _browser_runner_import(name, globals=None, locals=None, fromlist=(), level=0):
    root = name.split(".", 1)[0]
    if root in _blocked_modules:
        raise ImportError(f"'{root}' is not available in the browser code runner.")
    return _original_import(name, globals, locals, fromlist, level)
_builtins.__import__ = _browser_runner_import
`);

    self.postMessage({ id, type: "status", stage: "running", text: "Executing your Python script…" });
    const started = performance.now();
    await pyodide.runPythonAsync(code);
    self.postMessage({ id, type: "done", elapsed: performance.now() - started });
  } catch (error) {
    self.postMessage({
      id,
      type: "error",
      message: error && (error.stack || error.message) ? (error.stack || error.message) : String(error)
    });
  }
});
