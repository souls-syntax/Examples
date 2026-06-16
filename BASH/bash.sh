#!/bin/bash

# ============================================================
# BASH QUICK REFERENCE
# ============================================================

# --- Input / Output ---

read var                        # read input into var
read -a arr                     # read input into array, split on spaces
echo "hi"                       # print to stdout
echo "hi" > file                # redirect stdout to file (overwrite)
echo "hi" >> file               # redirect stdout to file (append)
echo "error" 2> errorlog        # redirect stderr to file
echo "all" &> logfile           # redirect both stdout and stderr


# --- Conditionals ---

test -e file                    # expression form
[ -e file ]                     # same, bracket form
[[ $ver == 5.* ]]               # extended, supports pattern matching and regex
(( $v ** 2 > 10 ))              # arithmetic evaluation
! [ $a = $b ]                   # negation, note space after !


# --- File Tests ---

[ -e file ]     # exists
[ -d file ]     # exists and is a directory
[ -f file ]     # exists and is a regular file
[ -r file ]     # exists and is readable
[ -s file ]     # exists and is not empty
[ -w file ]     # exists and is writable
[ -x file ]     # exists and is executable
[ -O file ]     # exists and owned by current user
[ -G file ]     # exists and group matches current user


# --- String Comparisons ---

[ "$a" = "$b" ]     # equal
[ "$a" != "$b" ]    # not equal
[ "$a" < "$b" ]     # less than (lexicographic)
[ "$a" > "$b" ]     # greater than (lexicographic)
[ -n "$a" ]         # length > 0 (not empty)
[ -z "$a" ]         # length == 0 (empty)


# --- Arithmetic Comparisons ---

[ $a -eq $b ]       # equal
[ $a -ne $b ]       # not equal
[ $a -gt $b ]       # greater than
[ $a -ge $b ]       # greater than or equal
[ $a -lt $b ]       # less than
[ $a -le $b ]       # less than or equal


# --- if / elif / else ---

if [ condition ]; then
    commands
elif [ condition ]; then
    commands
else
    commands
fi


# --- case ---

case $var in
    op1)
        commands;;
    op2 | op3)
        commands;;
    *)
        default_commands;;   # wildcard, like else
esac


# --- Loops ---

# for in
for var in list; do
    commands
done

# C style for
for (( i = 0; i < 10; i++ )); do
    echo $i
done

# while
while [ condition ]; do
    commands
done

# until -- opposite of while, runs until condition becomes true
until [ condition ]; do
    commands
done

# select -- interactive menu
select i in {1..10}; do
    case $i in
        1 | 2 | 3) echo "small";;
        8 | 9 | 10) echo "big";;
        *) echo "middle"; break;;
    esac
done


# --- Functions ---

myfunc() {
    commands
}

function myfunc() {     # alternate syntax
    commands
}

myfunc                  # call with no parens
myfunc arg1 arg2        # pass args, accessed inside as $1 $2 etc


# --- Read file line by line ---

while read line; do
    echo "$line"
done < file


# ============================================================
# GREP
# ============================================================

grep "pattern" file             # basic search
grep -i "pattern" file          # case insensitive
grep -v "pattern" file          # invert, lines that do NOT match
grep -n "pattern" file          # show line numbers
grep -r "pattern" dir/          # recursive search
grep -l "pattern" dir/          # only print filenames that match
grep -L "pattern" dir/          # only print filenames that do NOT match
grep -c "pattern" file          # count matching lines
grep -o "pattern" file          # print only the matching part
grep -m 5 "pattern" file        # stop after 5 matches
grep -E "pattern" file          # extended regex (ERE), same as egrep
grep -P "pattern" file          # perl regex


# ============================================================
# REGEX CHEATSHEET
# ============================================================

# BRE and ERE special chars
# .         any single char except newline
# *         zero or more of preceding
# [ ]       character class
# ^         start of line / negation inside [ ]
# $         end of line
# \         escape

# ERE only
# +         one or more
# ?         zero or one
# ( )       grouping
# {n,m}     between n and m occurrences

# Character classes
# [[:alpha:]]   alphabetic
# [[:digit:]]   digits
# [[:alnum:]]   alphanumeric
# [[:space:]]   whitespace
# [[:upper:]]   uppercase
# [[:lower:]]   lowercase
# [[:punct:]]   punctuation
# [[:print:]]   printable
# [[:blank:]]   space or tab

# Backreferences
# \1 through \9 -- refer to earlier capture groups
grep "\(hello\).*\1" file       # match line with two occurrences of hello


# ============================================================
# SORT
# ============================================================

sort file                       # sort alphabetically
sort -n file                    # sort numerically
sort -r file                    # reverse order
sort -f file                    # case insensitive
sort -u file                    # sort and remove duplicates
sort -b file                    # ignore leading blanks
sort -k2 file                   # sort by second field
sort -t: -k3 -n /etc/passwd     # sort passwd by uid (field 3, delimited by :)


# ============================================================
# UNIQ
# ============================================================

# note: uniq only removes ADJACENT duplicates, always sort first

sort file | uniq                # remove duplicates
sort file | uniq -c             # prefix each line with count
sort file | uniq -d             # only print duplicate lines
sort file | uniq -u             # only print unique lines
sort file | uniq -i             # case insensitive comparison


# ============================================================
# XARGS
# ============================================================

# xargs converts stdin into arguments for a command

cat files.txt | xargs rm               # delete all files listed in files.txt
find . -name "*.log" | xargs rm        # delete all .log files
find . -name "*.py" | xargs grep "TODO"  # grep inside all py files

xargs -n 2 command                     # pass at most 2 args per command invocation
xargs -I {} mv {} {}.bak               # replace {} with each input item
xargs -P 4 command                     # run up to 4 processes in parallel
xargs -0 command                       # handle null delimited input (safe for filenames with spaces)
find . -name "*.txt" -print0 | xargs -0 rm   # -print0 and -0 together handle spaces in filenames
xargs -p command                       # prompt before each execution
xargs -t command                       # print command before running it
