raw_logs = []
processed_logs = []


def menu():
    """
    Hien thi menu he thong
    """
    print("=" * 55)
    print("============= SECURITY LOG ANALYZER =============")
    print(
        "1. Nhap va lam sach du lieu Log tho\n" +
        "2. Loc cac Log canh bao muc do cao\n" +
        "3. Ma hoa dia chi IP\n" +
        "4. Dong he thong\n"
    )
    print("=" * 55)


def get_validate_input(message):
    """
    Kiem tra du lieu nhap vao
    """
    while True:
        value = input(message).strip()

        if value == "":
            print("Du lieu khong duoc de trong!")
            continue

        return value

def clean_logs():
    """
    Lam sach log bang maketrans va translate
    """
    print("\n--- NAP DU LIEU LOG ---")

    log_input = get_validate_input("Nhap chuoi log tho (cach nhau boi dau ;): ")

    remove_chars = str.maketrans("", "", "!@#$")
    clean_text = log_input.translate(remove_chars)
    logs = clean_text.split(";")
    clean_logs_list = []

    for item in logs:
        clean_logs_list.append(
            item.strip()
        )

    print(f"Da lam sach va luu " f"{len(clean_logs_list)} "f"dong log vao he thong.")

    return clean_logs_list


def filter_warning_logs(raw_logs):
    """
    Loc log ERROR va CRITICAL
    """
    if not raw_logs:
        print(
            "Chua co du lieu log, "
            "vui long thuc hien chuc nang 1"
        )
        return []

    print("\n--- LOC CANH BAO ---")

    filtered_logs = [
        item for item in raw_logs
        if "error" in item.lower()
        or "critical" in item.lower()
    ]

    if not filtered_logs:
        print(
            "Khong tim thay "
            "canh bao nguy hiem!"
        )
        return []

    print(f"Tim thay | {len(filtered_logs)} | canh bao nguy hiem:")

    for item in filtered_logs:
        print(f"- {item}")

    return filtered_logs


def mask_ip(processed_logs):
    """
    Ma hoa dia chi IP
    """
    if not processed_logs:
        print(
            "Chua co du lieu log, "
            "vui long thuc hien chuc nang 1"
)
        return []

    print("\n--- MA HOA IP ---")
    masked_logs = []

    for item in processed_logs:
        words = item.split()
        new_words = []

        for word in words:
            if "." in word:
                ip_parts = word.split(".")

                if len(ip_parts) == 4:
                    masked_ip = ".".join([ip_parts[0],ip_parts[1], "*", "*"])
                    new_words.append(masked_ip)
                else:
                    new_words.append(word)
            else:
                new_words.append(word)
        new_log = " ".join(new_words)
        masked_logs.append(new_log)
    print("Bao cao log an toan:")

    for index, item in enumerate(masked_logs, start=1):
        print(f"{index}. {item}")

    return masked_logs


def main():
    global raw_logs
    global processed_logs

    while True:
        menu()
        choice = get_validate_input("Chon chuc nang (1-4): ")
        match choice:
            case "1":
                raw_logs = clean_logs()
            case "2":
                processed_logs = (filter_warning_logs(raw_logs))
            case "3":
                mask_ip(processed_logs)
            case "4":
                print("Dong he thong!")
                break
            case _:
                print("Lua chon khong hop le!")
main()