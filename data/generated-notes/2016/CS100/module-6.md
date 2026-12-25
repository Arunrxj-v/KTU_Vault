# Computer Programming (CS100) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module moves from memory to persistent storage: data files. It covers formatted, unformatted and text files, the standard I/O functions for each, and command-line arguments. These mechanisms let programs read input from and store results to disk, and accept configuration from the shell - the last step toward real-world C utilities.

## Data files - formatted, unformatted and text files
A file is a sequence of bytes on disk, managed in C through a `FILE *` stream.

- Open/close: `FILE *fp = fopen("data.txt", "r");` ... `fclose(fp);` - always check `fp != NULL`.
- Modes: `"r"` read, `"w"` write (truncates), `"a"` append, `"r+"` read/write; add `b` for binary mode (`"rb"`, `"wb"`).
- Text files: `fprintf(fp, "%d %s\n", n, name);` and `fscanf(fp, "%d %s", &n, name);` - formatted human-readable I/O.
- Character/line I/O: `fputc`, `fgetc`, `fputs`, `fgets`.
- Unformatted (binary) files: `fwrite(&rec, sizeof(rec), 1, fp);` and `fread(&rec, sizeof(rec), 1, fp);` - raw bytes, ideal for structures.
- Position control: `rewind(fp)`, `fseek(fp, offset, SEEK_SET)`, `ftell(fp)`.
- End of file: check `fgetc(fp) != EOF` or `feof(fp)`.

**Exam tip:** Distinguish text vs binary files clearly: text stores characters subject to newline translation, binary stores exact memory bytes. `fprintf`/`fscanf` are formatted; `fread`/`fwrite` are unformatted.

## Command line arguments
`main` can receive arguments from the shell.

- Signature: `int main(int argc, char *argv[])`.
- `argc` is the number of arguments including the program name; `argv[i]` is a string, with `argv[0]` the program name and `argv[argc] == NULL`.
- Example: running `./copy in.txt out.txt` gives `argc = 3`, `argv[1] = "in.txt"`, `argv[2] = "out.txt"`.
- Arguments arrive as strings - convert numerics with `atoi`, `atof`, or `strtol`.
- Typical use: a file-copy utility that opens `argv[1]` for reading and `argv[2]` for writing, copying character by character.

**Exam tip:** Be ready to write a program that checks `argc` before using `argv`, and to explain why `argv` is `char **` (an array of string pointers).

## Quick self-check
1. What is the difference between `"w"` and `"a"` modes? - `"w"` truncates an existing file; `"a"` appends to the end.
2. Which functions read and write a structure in binary form? - `fwrite` and `fread`.
3. For `program -v file.txt`, what are `argc` and `argv[1]`? - `argc` is 3; `argv[1]` is `"-v"`.
