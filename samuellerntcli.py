from mailbox import linesep
from shlex import split
from shlex import split

from dimension_names import dimension_names



name = "Plaude Sprach Analyse"
print(f"{name:#^60}")
print(f"{name:#^40}")

dims = dimension_names()



for dims in dims:
    print(dims)

for i in dims:
    print(dims[i])
