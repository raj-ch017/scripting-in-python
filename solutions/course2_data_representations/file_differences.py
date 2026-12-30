"""

Course 2, Project: File Differences

Write five functions that find and show the first difference between two files:

1. singleline_diff         - the index of the first difference between two lines
2. singleline_diff_format  - a three line string that points to the difference
3. multiline_diff          - the line and index of the first difference between two lists of lines
4. get_file_lines          - the lines of a file, as a list
5. file_diff_format        - a four line string that shows the first difference between two files

Lines, indices and line numbers are all counted from 0.

"""

IDENTICAL = -1

def singleline_diff(line1, line2):
    """
    
    inputs:
      
      * line1 - first single line string
      * line2 - second single line string

    outputs:
      
      The index where the first difference between line1 and line2 occurs.
      Returns IDENTICAL if the two lines are the same.
      
    """
    shorter_length = min(len(line1), len(line2))
    
    for idx in range(shorter_length):
        if (line1[idx] != line2[idx]):
            return idx
    
    if (len(line1) == len(line2)):
        return IDENTICAL
        
    else:
        return shorter_length

def singleline_diff_format(line1, line2, idx):
    """
    
    inputs:
      
      * line1 - first single line string
      * line2 - second single line string
      * idx   - index at which to indicate the difference

    outputs:
      
      A three line string showing the location of the first difference
      between line1 and line2.
      Returns an empty string if either line contains a newline or
      carriage return, or if idx is not a valid index.
      
    """
    for line in (line1, line2):
        if ("\n" in line) or ("\r" in line):
            return ""
    
    shorter_length = min(len(line1), len(line2))
    
    if (idx < 0) or (idx > shorter_length):
        return ""
    
    separator = "=" * idx + "^"
    
    return line1 + "\n" + separator + "\n" + line2 + "\n"

def multiline_diff(lines1, lines2):
    """
    
    inputs:
      
      * lines1 - list of single line strings
      * lines2 - list of single line strings

    outputs:
      
      A tuple containing the line number and the index in that line where
      the first difference between lines1 and lines2 occurs.
      Returns (IDENTICAL, IDENTICAL) if the two lists are the same.
      
    """
    shorter_length = min(len(lines1), len(lines2))
    
    for line_num in range(shorter_length):
        diff_idx = singleline_diff(lines1[line_num], lines2[line_num])
        
        if (diff_idx != IDENTICAL):
            return (line_num, diff_idx)
    
    if (len(lines1) == len(lines2)):
        return (IDENTICAL, IDENTICAL)
        
    else:
        return (shorter_length, 0)

def get_file_lines(filename):
    """
    
    inputs:
      
      * filename - name of the file to read

    outputs:
      
      A list of lines from the file. Each line is a single line string
      with no newline or carriage return characters.
      
    """
    file_lines = []
    
    with open(filename) as text_file:
        for line in text_file:
            file_lines.append(line.rstrip("\r\n"))
    
    return file_lines

def file_diff_format(filename1, filename2):
    """
    
    inputs:
      
      * filename1 - name of the first file
      * filename2 - name of the second file

    outputs:
      
      A four line string showing the location of the first difference
      between the two files.
      Returns "No differences" and a newline if the files are identical.
      
    """
    lines1 = get_file_lines(filename1)
    lines2 = get_file_lines(filename2)
    
    line_num, diff_idx = multiline_diff(lines1, lines2)
    
    if (line_num == IDENTICAL):
        return "No differences\n"
    
    # if one file ends before the other, its missing line is shown as empty
    line1 = ""
    line2 = ""
    
    if (line_num < len(lines1)):
        line1 = lines1[line_num]
    
    if (line_num < len(lines2)):
        line2 = lines2[line_num]
    
    return "Line " + str(line_num) + ":\n" + singleline_diff_format(line1, line2, diff_idx)

if __name__ == "__main__":
    print(singleline_diff("abcd", "abef"))
    print(singleline_diff_format("abcd", "abef", 2))
    print(multiline_diff(["first line", "abcd"], ["first line", "abef"]))
