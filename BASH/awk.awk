# ============================================================
# AWK QUICK REFERENCE
# ============================================================

# basic syntax
awk 'pattern { action }' file
awk -F: '{ print $1 }' file         # -F sets field separator
awk -v var=value '{ print var }' file  # -v passes external variable in


# ============================================================
# BUILT-IN VARIABLES
# ============================================================

# $0        entire current record (line)
# $1..$n    nth field in current record
# NF        number of fields in current record
# NR        current record number (across all files)
# FNR       current record number (relative to current file)
# FS        field separator (default: whitespace), can be regex
# OFS       output field separator
# RS        record separator (default: newline)
# ORS       output record separator
# FILENAME  current file being processed
# ARGC      number of command line arguments
# ARGV      array of command line arguments
# ENVIRON   associative array of environment variables
# RSTART    start position of match() result
# RLENGTH   length of match() result
# SUBSEP    separator for multi-dimensional array subscripts


# ============================================================
# OPERATORS
# ============================================================

# Assignment:   = += -= *= /= %= ^=
# Arithmetic:   + - * / % ^ **
# Relational:   == != < <= > >=
# Logical:      && || !
# Regex match:  a ~ /regex/      match
#               a !~ /regex/     no match
# Ternary:      expr ? a : b
# Membership:   a in array
# Increment:    ++ --
# Concatenation: blank space between values


# ============================================================
# PATTERNS
# ============================================================

awk '/regex/ { action }' file           # run action on matching lines
awk '!/regex/ { action }' file          # run on non-matching lines
awk 'NR==1 { action }' file             # run on first line
awk 'NR>=2 && NR<=5 { action }' file    # run on lines 2-5
awk 'BEGIN { action }' file             # run before processing
awk 'END { action }' file               # run after processing


# ============================================================
# STRING FUNCTIONS
# ============================================================

length(s)               # length of string s, or $0 if omitted
index(s, t)             # position of t in s, 0 if not found
substr(s, i)            # substring of s starting at i
substr(s, i, n)         # substring of s starting at i, length n
tolower(s)              # lowercase
toupper(s)              # uppercase
strtonum(s)             # convert string to number

sub(r, s)               # replace first match of regex r with s in $0
sub(r, s, t)            # replace first match in t
gsub(r, s)              # replace all matches in $0
gsub(r, s, t)           # replace all matches in t
gensub(r, s, "g")       # replace all matches, returns new string (does not modify $0)
gensub(r, s, n)         # replace nth match

match(s, r)             # find regex r in s, sets RSTART and RLENGTH
split(s, a)             # split s into array a on FS
split(s, a, r)          # split s into array a on regex r
sprintf(fmt, ...)       # format string like printf, returns it


# ============================================================
# ARITHMETIC FUNCTIONS
# ============================================================

int(x)      # truncate to integer
sqrt(x)
log(x)      # natural log
exp(x)      # e^x
sin(x)
cos(x)
atan2(y, x)
rand()      # random float between 0 and 1
srand()     # seed random, use srand(time) for true random


# ============================================================
# ARRAYS
# ============================================================

arr[key] = value            # assignment, key can be string or number
for (var in arr) {          # iterate over keys (order not guaranteed)
    print var, arr[var]
}
delete arr[key]             # delete one element
delete arr                  # delete entire array
if (key in arr) { }         # check membership without creating element


# ============================================================
# CONTROL FLOW
# ============================================================

if (a > b) {
    print a
} else {
    print b
}

for (i = 1; i <= 10; i++) {
    print i
}

for (key in array) {
    print key, array[key]
}

while (a < n) {
    print a
    a++
}

do {
    print a
    a++
} while (a < n)

# break, continue, next, exit work as expected
# next -- skip to next record (like continue for the main loop)
# exit -- stop processing, jump to END block


# ============================================================
# INPUT / OUTPUT
# ============================================================

print $1, $2                # print fields separated by OFS
printf "%s %d\n", $1, $2   # formatted print
print > "file"              # redirect output to file
print >> "file"             # append to file
print | "command"           # pipe output to command
getline line < "file"       # read a line from file into var
close("file")               # close a file or pipe


# ============================================================
# COMMON EXAMPLES
# ============================================================

awk '{ print $1 }' file                         # print first field of every line
awk 'NR==1' file                                # print first line
awk 'END { print NR }' file                     # count lines
awk '{ sum += $1 } END { print sum }' file      # sum first column
awk -F: '{ print $1, $3 }' /etc/passwd          # print username and uid
awk '/error/ { print NR, $0 }' logfile          # print line number and line for errors
awk '{ gsub("[[:alnum:]]", "A", $1); print }' file  # replace alphanumerics in field 1 with A
awk '!seen[$0]++' file                          # remove duplicate lines (preserves order)
awk 'NF > 0' file                               # remove empty lines
awk '{ print NF }' file                         # print field count per line
