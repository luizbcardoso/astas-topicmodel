"""Execute selected cells of a notebook and save only their outputs.

Usage: run_cells.py NOTEBOOK SETUP_CELLS TARGET_CELLS [HELPER_CELL:STOP_TEXT ...]
  SETUP_CELLS   comma-separated indices run first, outputs discarded (imports, style, load)
  TARGET_CELLS  comma-separated indices whose outputs are written back
  HELPER        run only the part of a cell before STOP_TEXT (to reuse a function
                defined in a cell that also does network work), output discarded

Used to add analysis to a notebook without re-running cells that read live sources,
so the snapshot saved in the other cells stays as it was.
"""
import sys

import nbformat
from nbclient import NotebookClient


def main(path, setup, targets, helpers):
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(notebook, timeout=600, kernel_name='python3', resources={'metadata': {'path': '.'}})
    order = sorted(set(setup) | set(targets) | set(helpers))
    with client.setup_kernel():
        for index in order:
            if index in helpers:
                source = ''.join(notebook.cells[index].source).split(helpers[index])[0]
                client.execute_cell(nbformat.v4.new_code_cell(source), index)
            else:
                client.execute_cell(notebook.cells[index], index)
    saved = nbformat.read(path, as_version=4)
    for index in targets:
        saved.cells[index] = notebook.cells[index]
        for output in notebook.cells[index].outputs:
            print(output.get('text', ''), end='')
    nbformat.write(saved, path)


def indices(argument):
    return [int(value) for value in argument.split(',') if value]


if __name__ == '__main__':
    helper_cells = {}
    for argument in sys.argv[4:]:
        cell, stop_text = argument.split(':', 1)
        helper_cells[int(cell)] = stop_text
    main(sys.argv[1], indices(sys.argv[2]), indices(sys.argv[3]), helper_cells)
