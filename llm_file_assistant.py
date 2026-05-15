import fs_tools


def run_assistant(user_input):

    user_input = user_input.lower()


    # simple tool calling logic

    if "list" in user_input:

        result = fs_tools.list_files("resumes")

        print("\nTOOL OUTPUT:")
        print(result)


    elif "read" in user_input:

        result = fs_tools.read_file("resumes/resume1.txt")

        print("\nTOOL OUTPUT:")
        print(result)


    elif "python" in user_input:

        result = fs_tools.search_in_file("resumes/resume1.txt", "python")

        print("\nTOOL OUTPUT:")
        print(result)


    else:

        print("Try different query")



while True:

    user_input = input("\nAsk something: ")

    run_assistant(user_input)