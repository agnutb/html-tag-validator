import sys
from validator import validate_html

if len(sys.argv) != 2:
    print("Usage: python main.py file.html")
else:
    validate_html(sys.argv[1])


