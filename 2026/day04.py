def main():
    with open("input04.txt", "r") as f:
        data = f.read().splitlines()
    
    silver = 0
    gold = 0

    def get_min_seq(barcode):
        for i in range(len(barcode)):
            seq = barcode[:i+1]
            repeating_seq = seq * (int(len(barcode) / len(seq)) + 1)
            seq_jokers = ['?'] * len(seq)
            
            seq_i = 0
            valid = True
            for i, c in enumerate(barcode):

                if seq_i >= len(seq):
                    seq_i = 0

                if c != '?' and repeating_seq[i] != '?':
                    if c != repeating_seq[i]:
                        valid = False
                        break
                
                if c != '?' and repeating_seq[i] == '?':
                    if seq_jokers[seq_i] in (c, '?'):
                        seq_jokers[seq_i] = c
                    else:
                        valid = False
                        break
                
                seq_i += 1

            if valid:
                return seq

    for row in data:
        silver += len(get_min_seq(row))

    big_barcode = "".join(data)
    gold += len(get_min_seq(big_barcode))

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()