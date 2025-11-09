def uniquewords(input_path='input.txt',output_path='unique.txt'):
    try:
        with open(input_path,'r')as file:
            words=file.readlines()
    except FileNotFoundError:
        print("File was not found")
        return
    unique_lines=[]
    seen=set()
    for line in words :

        if line not in seen:
            unique_lines.append(line)
            seen.add(line)
    with open(output_path,'w') as fout:
        fout.writelines(unique_lines)

def main():
    uniquewords()

main()

