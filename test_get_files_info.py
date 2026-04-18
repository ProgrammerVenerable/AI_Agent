from functions.get_files_info import get_files_info

def main():
    test1 = get_files_info("calculator", ".")
    test2 = get_files_info("calculator", "pkg")
    test3 = get_files_info("calculator", "/bin")
    test4 = get_files_info("calculator", "../")

    print(test1)
    print()
    print(test2)
    print()
    print(test3)
    print()
    print(test4)

main()