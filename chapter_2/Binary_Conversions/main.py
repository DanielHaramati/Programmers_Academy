

def decimal_to_binary(decimal_number: int, bits_count: int = 8): #needs to be a pos number
      return format(decimal_number, f"0{bits_count}b")



def complement_two(binary_val, bits_count: int = 8):
      binary_val = binary_val.zfill(bits_count)

      flipped = ""
      for bit in binary_val:
            if bit == "1": flipped += "0"
            else: flipped += "1"

      result_int = int(flipped, 2) + 1

      return format(result_int, f"0{bits_count}b")


def main():
    num = int(input("please enter a num: "))
    bits_count = int(input("enter bits amount: \n"))

    num_in_binary = decimal_to_binary(num, bits_count)
    result = complement_two(num_in_binary, bits_count)

    print(result)

if __name__ == "__main__":
      main()