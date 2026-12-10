test1 = 'abbcdecab'
test2 = 'hello python'
test3 = 'check longest non repeating string'
test4 = 'hello this is python'

def longest_non_repeat(string):
    l_subs = ""
    i = j = 0
    d = {}
    while j < len(string):
        if string[ j ] in string[ i : j ] :
            i = d[string[ j ]] + 1
        d[string[ j ]] = j
        j += 1

        if len(l_subs) < len(string[ i : j ]) :
            l_subs = string[ i : j ]
    return l_subs

print(longest_non_repeat(test4))