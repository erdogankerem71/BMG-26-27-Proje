#Mini CPU Akümülatör Simülatörü
VALID_WITH_OPERAND = {"LOAD", "ADD", "SUB", "MUL"}

def read_program():
    """Kullanicidan komutlari alir ve hafizaya (liste) yazar."""
    print("Komutlari tek tek girin (örn: LOAD 10). Bitirmek için HALT yazın.")
    memory = []
    while len(memory) < 5:
        line = input(f"Adres {len(memory)}: ").strip().upper()
        parts = line.split()

        if len(parts) == 1 and parts[0] == "HALT":
            memory.append(("HALT", None))
            break
        if len(parts) == 2 and parts[0] in VALID_WITH_OPERAND:
            try:
                memory.append((parts[0], int(parts[1])))
            except ValueError:
                print("Hata: X bir tamsayı olmalı.")
        else:
            print("Hata: geçersiz komut. Örnek: LOAD 10, ADD 5, SUB 3, MUL 2, HALT")

    if not memory or memory[-1][0] != "HALT":
        memory.append(("HALT", None))  # program mutlaka durmalı
    return memory


def run(memory):
    """Makine döngüsü: her adımda Fetch, Decode, Execute."""
    pc = 0   # Program Counter
    acc = 0  # Akümülatör
    ir = None  # Instruction Register
    running = True

    print("\n--- Simülasyon başlıyor ---")
    while running:
        # FETCH: sıradaki komutu hafızadan IR'ye getir, PC'yi artır
        ir = memory[pc]
        pc += 1

        # DECODE: komutu işlem kodu ve operand olarak ayır
        opcode, operand = ir

        # EXECUTE: işlemi yürüt
        if opcode == "LOAD":
            acc = operand
        elif opcode == "ADD":
            acc += operand
        elif opcode == "SUB":
            acc -= operand
        elif opcode == "MUL":
            acc *= operand
        elif opcode == "HALT":
            running = False

        cmd = opcode if operand is None else f"{opcode} {operand}"
        print(f"[{cmd}] PC: {pc} | Akümülatör: {acc}")

    print("--- Program durdu (HALT) ---")
    print(f"Son değer: {acc}")


if __name__ == "__main__":
    run(read_program())
