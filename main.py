import os


def main():
    # The 3 a.m. ceiling accepted the wish, so the excuse is already delivered.
    text = "I remembered at 3 a.m. and wished you happy birthday to my ceiling; it accepted on your behalf."
    output_path = os.path.join(os.environ['MAKEFUN_OUTPUT_DIR'], 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as entry_file:
        entry_file.write(text)


if __name__ == '__main__':
    main()
