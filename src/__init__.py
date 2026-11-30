# __init__.py executes when the package (this folder) is imported for the
#<<<<<<< HEAD
# first time. It is good practice to not include logic in __init__.py, but
# list artifacts exposed from the package. In that sence, 'imports' can be
# viewed as 'exports' of this package.

#from .main import main
#from .collections.collection import Collection
#=======
# first time from another module. It is good practice to not include logic
# in __init__.py, but what is exported from the package.
# 
#from .expressions import Expressions, main
#>>>>>>> 1dda70d22d02bdadc8748a6bda8dd46120e5856c

# Exports of the src package.

from .main import main as original_main
from .collections.collection import Collection
from .expressions import Expressions, main