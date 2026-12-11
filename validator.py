from stack import Stack

def validate_html(file_name):
    try:
        file = open(file_name, 'r', encoding = 'utf-8')
        content = file.read()
        file.close()

    except:
        print("could not open file.")
        return

    print("File loaded successfully")
