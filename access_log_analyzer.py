import re
import os
import pickle

def read_file(file):
    if not os.path.exists(file):
        raise FileNotFoundError("File does not exist!\n")

    if os.path.getsize(file) == 0:
        raise ValueError("File is empty!\n")

    with open(file, "r") as f:
        return f.readlines()



def save_to_file(data, file):
    with open(file, "wb") as f:
        pickle.dump(data, f)
        print(f"File successfully saved to: {file}!\n")



def search_for_keyword(file, keyword):
    results = []
    for line in file:
        if keyword in line:
            results.append(line)
    return results


def check_failed_ips(file):
    failed = []
    for line in file:
        if "failed" in line.lower():
            match = re.search(r"(\d+\.\d+\.\d+\.\d+)", line)
            ip = match.group(1) if match else "unknown IP"
            if ip not in match:
                failed[ip] = 0
            failed[ip] += 1
    return failed

def view_keyword_summary(file):
    keywords = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in file:
        for key in keywords:
            if key in line:
                keywords[key] += 1
    return keywords


def main():
    try:
        log_path = input(f"Insert log file path: \n")
        logs = read_file(log_path)
    except (FileNotFoundError, ValueError) as e:
        print(e)
        return

    # main loop
    while True:
        choice = input(
            f"\nWhat do you want to do next?\n"
            f"(1) Search for keyword\n"
            f"(2) View failed attempts by IP\n"
            f"(3) View log summary\n"
            f"(4) Exit program\n"
        ).strip()



        if choice == "1":
            while True:
                key = input(f"\nInsert keyword for search or type 'DONE': \n")
                if not key:
                    print(f"\nKeyword missing!\n")
                    continue
                if key == "DONE":
                    print(f"\nFinished searching...\n")
                    break
                results = search_for_keyword(logs, key)
                print(f"Found {len(results)} lines!\n")
                for r in results[:30]:
                    print(r.strip())

                save_to_file(results, "keyword_search.pkl")

        elif choice == "2":
            failed = check_failed_ips(logs)
            print(f"Failed attempts by IP: \n")
            for ip, count in failed:
                print(f"{ip}: {count}")

            save_to_file(failed, "failed_attempts.pkl")

        elif choice == "3":
            summary = view_keyword_summary(logs)
            print(f"Keyword summary: \n")
            for key, value in summary.items():
                print(f"{key} - > {value}")

            save_to_file(summary, "keyword_summary.pkl")

        elif choice == "4":
            print(f"Disconnecting...\n")
            break

        else:
            print(f"Option out of range!\n")

if __name__ == "__main__":
    main()