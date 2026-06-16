# ============================================================
# SED QUICK REFERENCE
# ============================================================

# basic syntax
sed 'command' file
sed -n 'command' file       # -n suppresses default print, use with p to print selectively
sed -i 'command' file       # -i edit file in place
sed -i.bak 'command' file   # -i.bak edit in place, keep backup as file.bak
sed -e 'cmd1' -e 'cmd2'     # multiple commands


# ============================================================
# ACTIONS
# ============================================================

# p     print pattern space
# d     delete pattern space, skip to next line
# s     substitute: s/pattern/replacement/flags
# =     print current line number
# #     comment
# i     insert text above current line
# a     append text below current line
# c     replace current line with text
# q     quit, stop processing


# ============================================================
# SUBSTITUTION FLAGS
# ============================================================

s/old/new/          # replace first occurrence
s/old/new/g         # replace all occurrences (global)
s/old/new/2         # replace 2nd occurrence only
s/old/new/gi        # global + case insensitive
s/old/new/w out.txt # write only substituted lines to file
s/old/new/e         # substitute then execute result as shell command


# ============================================================
# WORKING ON SPECIFIC LINES
# ============================================================

sed '3p' file               # print line 3 (plus all other lines)
sed -n '3p' file            # print only line 3
sed -n '5,7p' file          # print lines 5 to 7
sed -n '5~3p' file          # print every 3rd line starting from line 5
sed '1d' file               # delete first line
sed '$d' file               # delete last line
sed '7 s/old/new/' file     # substitute only on line 7
sed '3a appended text' file # append text after line 3
sed '$a appended text' file # append text at end of file
sed '3i inserted text' file # insert text before line 3
sed '3c replaced line' file # replace line 3 entirely
sed '/pattern/d' file       # delete lines matching pattern
sed '/pattern/p' file       # print lines matching pattern


# ============================================================
# GROUPING AND BACKREFERENCES
# ============================================================

# use \( \) to capture groups
# use \1 \2 \3 to reference them in replacement

# extract first comma-separated field
sed 's/\([^,]*\),.*/\1/g' file

# swap two fields
sed 's/\([^ ]*\) \([^ ]*\)/\2 \1/' file

# wrap R followed by digits in brackets
echo "R23 Rbas R345" | sed 's/\(R\)\([0-9]\)/[\1]\2/g'
# output: [R]3 Rbas [R]45 (note: only first digit is part of match here)

# reverse R and its following number
echo "abc R23 R345" | sed 's/\(R\)\([0-9]*\)/\2\1/g'
# output: abc 23R 345R


# ============================================================
# PROGRAMMING
# ============================================================

# :label    define a label
# b label   branch unconditionally to label
# t label   branch to label only if substitution was made since last line/t
# T label   branch to label only if NO substitution was made
# N         append next line to pattern space (for multiline processing)
# x         exchange pattern space and hold space
# w file    write pattern space to file

# loop example -- remove leading spaces
sed ':loop; s/^  / /; t loop' file
# keep substituting two spaces with one until no match

# multiline -- join line ending with backslash to next line
sed -n '/\\$/ { N; s/\\\n//; p }' file


# ============================================================
# COMMON EXAMPLES
# ============================================================

sed -n '/error/p' logfile                   # grep-like, print matching lines
sed '/^#/d' file                            # remove comment lines
sed '/^$/d' file                            # remove empty lines
sed 's/^/    /' file                        # indent every line by 4 spaces
sed 's/ *$//' file                          # strip trailing whitespace
sed 's/^[[:space:]]*//' file               # strip leading whitespace
sed -n '10,20p' file                        # print lines 10 to 20
sed '1~2d' file                             # delete every odd line
sed -i 's/foo/bar/g' file                   # in place replace foo with bar
sed 's/[0-9]//g' file                       # remove all digits
sed 's/./*/g' file                          # replace every char with *
echo "hello world" | sed 's/\b\w/\u&/g'    # capitalize first letter of each word (GNU sed)
