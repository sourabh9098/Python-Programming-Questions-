test1 = 'abbcdecab'
test2 = 'hello python'
test3 = 'check longest non repeating string'
test4 = 'hello this is python'

def longest_non_repeat(string):

    # Store the longest substring
    l_subs = ""

    # Initialize sliding window pointer
    i = j = 0

    # Store characters and their latest indexes
    d = {}

    while j < len(string):
        # Check whether the current element exists inside the current window
        if string[ j ] in string[ i : j ] :

            # Move the starting pointer after
            # the previous occurrence
            i = d[string[ j ]] + 1

        # Update the latest index of the character
        d[string[ j ]] = j

        # Move the ending pointer
        j += 1

        # if the old longest substring is smaller than letest then Update l_subs
        if len(l_subs) < len(string[ i : j ]) :
            l_subs = string[ i : j ]
    return l_subs

print(longest_non_repeat(test4))