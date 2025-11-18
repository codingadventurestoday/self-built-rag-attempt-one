import json 

def python_data():
    file_path = "data/movies.json"

    try:
        with open(file_path, 'r') as f:
            data = json.load(f)

    except FileNotFoundError:
        print("Path not found")
    except json.JSONDecodeError:
        print("COuld not decode JSON")
    except Exception as e:
        print(e)

    else:
        return data
