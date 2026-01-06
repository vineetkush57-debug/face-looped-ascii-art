

cols = 60  # line width
rows = 2   # number of dotted lines

for r in range(rows):
    for c in range(cols):
        print('.', end='')
    print()
# width = 60

# for i in range(width):
#     if i == 23:             # first ':'
#         print(':', end='')
#     elif 24 <= i <= 28:     # SSSSS
#         print('S', end='')
#     elif i in [29, 30]:     # ::
#         print(':', end='')
#     else:                   # rest dots
#         print('.', end='')
width = 60

# Line 1
for i in range(width):
    if i in [0,1]:           # first ::
        print(':', end='')
    elif 2 <= i <= 21:       # dots
        print('.', end='')
    elif i in [22,23]:       # next ::
        print(':', end='')
    elif i == 24:            # first S
        print('S', end='')
    elif 25 <= i <= 32:      # ########
        print('#', end='')
    elif 33 <= i <= 34:      # SSSS
        print('S', end='')
    else:                    # remaining dots
        print('.', end='')
print()

# Line 2
for i in range(width):
    if 21 <= i <= 22:        # first S
        print('S', end='')
    elif 23 <= i <= 24:      # #
        print('#', end='')
    elif 25 <= i <= 26:      # @@
        print('@', end='')
    elif 27 <= i <= 29:      # ###
        print('#', end='')
    elif 30 <= i <= 32:      # SSS
        print('S', end='')
    elif 33 <= i <= 35:      # ##
        print('#', end='')
    elif i == 36:            # #
        print('#', end='')
    else:
        print('.', end='')
print()

# //////////////////////
width = 60

for i in range(width):
    if 19 <= i <= 21:        # first ###
        print('#', end='')
    elif 22 <= i <= 25:      # @@@@
        print('@', end='')
    elif 26 <= i <= 31:      # ######
        print('#', end='')
    elif 32 <= i <= 33:      # SS
        print('S', end='')
    elif 34 <= i <= 35:      # ##
        print('#', end='')
    elif 36 <= i <= 37:      # @@
        print('@', end='')
    else:                    # remaining dots
        print('.', end='')
print()

# /////////////
width = 60

for i in range(width):
    if 18 <= i <= 21:       # S####
        print('S', end='')
    elif 22 <= i <= 25:     # @@@@
        print('@', end='')
    elif 26 <= i <= 30:     # #####
        print('#', end='')
    elif i == 31:            # @
        print('@', end='')
    elif i == 32:            # #
        print('#', end='')
    elif i == 33:            # :
        print(':', end='')
    elif i == 34:            # S
        print('S', end='')
    elif 35 <= i <= 36:      # #@
        print('#', end='')
    elif i == 37:            # @
        print('@', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# /////////////////
width = 60

for i in range(width):
    if i == 17:             # first :
        print(':', end='')
    elif 18 <= i <= 22:     # #####
        print('#', end='')
    elif 23 <= i <= 27:     # @@@@@
        print('@', end='')
    elif 28 <= i <= 31:     # ####
        print('#', end='')
    elif i == 32:            # S
        print('S', end='')
    elif i == 33:            # :
        print(':', end='')
    elif i == 34:            # .
        print('.', end='')
    elif i == 35:            # :
        print(':', end='')
    elif i == 36:            # S
        print('S', end='')
    elif i == 37:            # #
        print('#', end='')
    elif 38 <= i <= 39:      # @@
        print('@', end='')
    elif i == 40:            # #
        print('#', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# //////////////////
width = 60

for i in range(width):
    if i == 16:             # first :
        print(':', end='')
    elif 17 <= i <= 19:     # #@@
        print('#', end='')
    elif 20 <= i <= 21:     # #
        print('@', end='')
    elif 22 <= i <= 25:     # ##
        print('#', end='')
    elif i == 26:            # @
        print('@', end='')
    elif i == 27:            # S
        print('S', end='')
    elif 28 <= i <= 30:      # :::
        print(':', end='')
    elif 31 <= i <= 36:      # ...... (dots between colons)
        print('.', end='')
    elif i == 37:            # :
        print(':', end='')
    elif i == 38:            # S
        print('S', end='')
    elif i == 39:            # @
        print('@', end='')
    elif i == 40:            # @
        print('@', end='')
    elif i == 41:            # :
        print(':', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# /////////////////
width = 60

for i in range(width):
    if i == 16:             # first S
        print('S', end='')
    elif 17 <= i <= 21:     # @@@@@
        print('@', end='')
    elif i == 22:            # #
        print('#', end='')
    elif 23 <= i <= 25:      # @@
        print('@', end='')
    elif i == 26:            # #
        print('#', end='')
    elif i == 27:            # :
        print(':', end='')
    elif 28 <= i <= 34:      # dots before last S@#
        print('.', end='')
    elif i == 35:            # :
        print(':', end='')
    elif i == 36:            # :
        print(':', end='')
    elif i == 39:            # S
        print('S', end='')
    elif i == 40:            # @
        print('@', end='')
    elif i == 41:            # #
        print('#', end='')
    else:
        print('.', end='')
print()

# ///////////////
width = 60

for i in range(width):
    if i == 15:              # first :
        print(':', end='')
    elif i == 16:            # #
        print('#', end='')
    elif 17 <= i <= 22:      # @@@@@@
        print('@', end='')
    elif 23 <= i <= 24:      # ##
        print('#', end='')
    elif i in [25,26]:       # ::
        print(':', end='')
    elif 27 <= i <= 31:      # SSSSS
        print('S', end='')
    elif i == 32:            # :
        print(':', end='')
    elif i == 33:            # S
        print('S', end='')
    elif 34 <= i <= 36:      # ##
        print('#', end='')
    elif 37 <= i <= 39:      # SSS
        print('S', end='')
    elif i == 40:            # #
        print('#', end='')
    elif i == 41:            # @
        print('@', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# //////////
width = 60

for i in range(width):
    if i == 15:              # first S
        print('S', end='')
    elif i == 16:            # #
        print('#', end='')
    elif 17 <= i <= 22:      # @@@@@@
        print('@', end='')
    elif i == 23:            # #
        print('#', end='')
    elif 24 <= i <= 25:      # SS
        print('S', end='')
    elif 26 <= i <= 30:      # #####
        print('#', end='')
    elif i == 31:            # S
        print('S', end='')
    elif i == 32:            # :
        print(':', end='')
    elif i == 33:            # .
        print('.', end='')
    elif i == 34:            # S
        print('S', end='')
    elif i == 35:            # ####
        print('#', end='')
    elif i == 39:            # S
        print('S', end='')
    elif i == 40:            # :
        print(':', end='')
    elif i == 41:            # #
        print('#', end='')
    elif i == 42:            # S
        print('S', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# ///////
width = 60

for i in range(width):
    if i in [14,15]:          # :#
        print(':', end='')
    elif 16 <= i <= 21:       # @@@@@@
        print('@', end='')
    elif i in [22,23]:        # ##
        print('#', end='')
    elif i == 24:             # :
        print(':', end='')
    elif 25 <= i <= 27:       # SSS
        print('S', end='')
    elif 28 <= i <= 30:       # :::
        print(':', end='')
    elif 31 <= i <= 33:       # ... (dots)
        print('.', end='')
    elif 34 <= i <= 37:       # ::::
        print(':', end='')
    elif i == 41:             # S
        print('S', end='')
    elif i ==42:             # #
        print('#', end='')
    else:                     # remaining dots
        print('.', end='')
print()
# //////////////////
width = 60

for i in range(width):
    if i == 14:             # S
        print('S', end='')
    elif i in [15,16]:      # ##
        print('#', end='')
    elif 17 <= i <= 22:     # @@@@@@
        print('@', end='')
    elif i in [23,24]:      # ##
        print('#', end='')
    elif i == 25:            # :
        print(':', end='')
    elif 26 <= i <= 30:      # dots .....
        print('.', end='')
    elif i in [31,32,33,34]: # :...:
        print(':', end='')
    elif i == 41:            # S
        print('S', end='')
    elif i == 42:            # #
        print('#', end='')
    elif i == 43:            # S
        print('S', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# //////
width = 60

for i in range(width):
    if i == 14:             # S
        print('S', end='')
    elif i == 15:            # #
        print('#', end='')
    elif i == 16:            # @
        print('@', end='')
    elif 17 <= i <= 24:      # #@@@@@@@
        if i == 17 or i == 18 or i == 24:
            print('#', end='')
        else:
            print('@', end='')
    elif 31 <= i <= 33:      # ::
        print(':', end='')
    elif i == 34:            # S
        print('S', end='')
    elif i == 35:            # S
        print('S', end='')
    elif i == 36:            # :
        print(':', end='')
    elif i == 40:            # S
        print('S', end='')
    elif i == 41:            # #
        print('#', end='')
    elif i == 42:            # S
        print('S', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# /////////

width = 60

for i in range(width):
    if i == 14:             # S
        print('S', end='')
    elif i == 15:           # #
        print('#', end='')
    elif i == 16:            # @
        print('@', end='')
    elif i == 17:            # @
        print('@', end='')
    elif i == 18:            # #
        print('#', end='')
    elif 19 <= i <= 26:      # @@@@@@@
        print('@', end='')
    elif 27 <= i <= 33:      # :::::::
        print(':', end='')
    elif 34 <= i <= 35:      # SS
        print('S', end='')
    elif 36 <= i <= 39:      # ::::
        print(':', end='')
    elif i == 40:            # S
        print('S', end='')
    elif i == 41:            # #
        print('#', end='')
    elif i == 42:            # #
        print('#', end='')
    elif i == 43:            # #
        print('#', end='')
    elif i == 44:            # :
        print(':', end='')
    else:                    # remaining dots
        print('.', end='')
print()
# /////////
width = 60

for _ in range(2):  # repeat line 2 times
    for i in range(width):
        if 14 <= i <= 16:        # ###
            print('#', end='')
        elif 17 <= i <= 18:      # @@
            print('@', end='')
        elif 19 <= i <= 26:      # #@@@@@@@
            if i == 19:
                print('#', end='')
            else:
                print('@', end='')
        elif 27 <= i <= 36:      # SSSSSSSSSS
            print('S', end='')
        elif i == 37:             # :
            print(':', end='')
        elif i == 38:             # S
            print('S', end='')
        elif i == 39:             # #
            print('#', end='')
        elif i == 40:             # @
            print('@', end='')
        elif i == 41:             # #
            print('#', end='')
        elif i == 42:             # #
            print('#', end='')
        else:                     # remaining dots
            print('.', end='')
    print()  # new line after each repetition

# ///////////////////////

width = 60

# Line 1
for i in range(width):
    if i == 13:              # :
        print(':', end='')
    elif 14 <= i <= 17:      # ####
        print('#', end='')
    elif 18 <= i <= 19:      # @@
        print('@', end='')
    elif 20 <= i <= 26:      # #@@@@@@@
        if i == 20:
            print('#', end='')
        else:
            print('@', end='')
    elif i == 27:            # S
        print('S', end='')
    elif 28 <= i <= 31:      # ::::
        print(':', end='')
    elif i == 32:            # S
        print('S', end='')
    elif i == 33:            # #
        print('#', end='')
    elif 34 <= i <= 37:      # @@@@
        print('@', end='')
    elif i == 38:            # #
        print('#', end='')
    elif 39 <= i <= 42:      # ####
        print('#', end='')
    else:                    # remaining dots
        print('.', end='')
print()

# Line 2
for i in range(width):
    if i == 13:             # S
        print('S', end='')
    elif i == 14:           # @
        print('@', end='')
    elif i == 15:           # @
        print('@', end='')
    elif i == 16:           # #
        print('#', end='')
    elif 17 <= i <= 20:     # ####
        print('#', end='')
    elif 21 <= i <= 24:     # @@
        print('@', end='')
    elif i == 25:           # #
        print('#', end='')
    elif 26 <= i <= 29:     # @@@@
        print('@', end='')
    elif 30 <= i <= 33:     # ####
        print('#', end='')
    elif 34 <= i <= 41:     # @@@@@@@@
        print('@', end='')
    elif i == 42:           # #
        print('#', end='')
    elif i == 43:           # :
        print(':', end='')
    else:                   # remaining dots
        print('.', end='')
print()
# //////////
width = 60

for i in range(width):
    if 6 <= i <= 8:            # ::: 
        print(':', end='')
    elif i == 9:                # .
        print('.', end='')
    elif i == 10:               # :
        print(':', end='')
    elif i == 11:               # .
        print('.', end='')
    elif i == 12:               # :
        print(':', end='')
    elif 13 <= i <= 20:         # ########
        print('#', end='')
    elif i == 21:               # @
        print('@', end='')
    elif i == 22:               # #
        print('#', end='')
    elif 23 <= i <= 25:         # @@@
        print('@', end='')
    elif i == 26:               # #
        print('#', end='')
    elif i == 27:               # @@
        print('@', end='')
    elif 28 <= i <= 35:         # ####@@@@
        print('#', end='')
    elif i == 36:               # #
        print('#', end='')
    elif i == 37:               # @
        print('@', end='')
    elif i == 38:               # #
        print('#', end='')
    elif i == 39:               # @
        print('@', end='')
    elif i == 40:               # #
        print('#', end='')
    elif i == 41:               # @
        print('@', end='')
    elif i == 42:               # #
        print('#', end='')
    elif i == 43:               # #
        print('#', end='')
    elif i == 44:               # #
        print('#', end='')
    elif i == 45:               # #
        print('#', end='')
    else:                       # remaining dots
        print('.', end='')
print()
# /////////////
width = 60

for i in range(width):
    if i == 11:               # :
        print(':', end='')
    elif 12 <= i <= 21:       # ##########
        print('#', end='')
    elif i == 22:              # @
        print('@', end='')
    elif i == 23:              # #
        print('#', end='')
    elif i == 24:              # #
        print('#', end='')
    elif i == 25:              # @@
        print('@', end='')
    elif i == 26:              # ##
        print('#', end='')
    elif 27 <= i <= 30:        # ####
        print('#', end='')
    elif 31 <= i <= 34:        # @@@@
        print('@', end='')
    elif 35 <= i <= 42:        # @@@@@@@@
        print('@', end='')
    elif i == 43:              # #
        print('#', end='')
    elif i == 44:              # #
        print('#', end='')
    elif i == 45:              # #
        print('#', end='')
    elif i == 46:              # #
        print('#', end='')
    elif i == 47:              # :
        print(':', end='')
    else:                      # remaining dots
        print('.', end='')
print()
# //////
width = 60

for i in range(width):
    if 7 <= i <= 9:          # :::
        print(':', end='')
    elif i == 10:             # S
        print('S', end='')
    elif i == 11:             # S
        print('S', end='')
    elif i == 12:             # #
        print('#', end='')
    elif i == 17:             # @@
        print('@', end='')
    elif 18 <= i <= 29:       # ########
        print('#', end='')
    elif i == 30:             # @@
        print('@', end='')
    elif i == 31:             # #
        print('#', end='')
    elif i == 32:             # @@@
        print('@', end='')
    elif i == 33:             # #
        print('#', end='')
    elif i == 34:             # @@
        print('@', end='')
    elif i == 35:             # ####
        print('#', end='')
    elif i == 36:             # @@@@@@
        print('@', end='')
    elif i == 37:             # #
        print('#', end='')
    elif i == 38:             # ##
        print('#', end='')
    elif i == 39:             # #
        print('#', end='')
    elif i == 40:             # S
        print('S', end='')
    else:                     # remaining dots
        print('.', end='')
print()
# /////
width = 60

for i in range(width):
    if 4 <= i <= 5:                # ::
        print(':', end='')
    elif 6 <= i <= 17:             # SSSSSSSSSSSS
        print('S', end='')
    elif 18 <= i <= 21:            # ####
        print('#', end='')
    elif 22 <= i <= 23:            # @@
        print('@', end='')
    elif i == 24:                  # #
        print('#', end='')
    elif 25 <= i <= 26:            # @@
        print('@', end='')
    elif 27 <= i <= 28:            # ##
        print('#', end='')
    elif i == 29:                  # @
        print('@', end='')
    elif 30 <= i <= 34:            # #####
        print('#', end='')
    elif 35 <= i <= 38:            # SSSS
        print('S', end='')
    elif 39 <= i <= 41:            # ###
        print('#', end='')
    else:                          # dots
        print('.', end='')

print()


# ////////////////////////////////////////////////////////////////////
width = 60

for i in range(width):
    if 7 <= i <= 9:            # :::
        print(':', end='')
    elif 10 <= i <= 11:        # SS
        print('S', end='')
    elif i == 12:              # #
        print('#', end='')
    elif 13 <= i <= 14:        # @@
        print('@', end='')
    elif 15 <= i <= 22:        # ########
        print('#', end='')
    elif 23 <= i <= 25:        # @@@
        print('@', end='')
    elif i == 26:              # #
        print('#', end='')
    elif 27 <= i <= 28:        # @@
        print('@', end='')
    elif 29 <= i <= 32:        # ####
        print('#', end='')
    elif 33 <= i <= 43:        # @@@@@@@@@@@
        print('@', end='')
    elif 44 <= i <= 46:        # ###
        print('#', end='')
    elif i == 47:              # S
        print('S', end='')
    else:                      # dots
        print('.', end='')

print()
# //////////
width = 60

for i in range(width):
    if 4 <= i <= 5:              # ::
        print(':', end='')
    elif 6 <= i <= 11:           # SSSSSS
        print('S', end='')
    elif 12 <= i <= 13:          # ##
        print('#', end='')
    elif 14 <= i <= 15:          # @@
        print('@', end='')
    elif 16 <= i <= 23:          # ########
        print('#', end='')
    elif 24 <= i <= 26:          # @@@
        print('@', end='')
    elif i == 27:                # #
        print('#', end='')
    elif 28 <= i <= 29:          # @@
        print('@', end='')
    elif 30 <= i <= 32:          # ###
        print('#', end='')
    elif 33 <= i <= 43:          # @@@@@@@@@@@
        print('@', end='')
    elif 44 <= i <= 47:          # ####
        print('#', end='')
    elif i == 48:                # S
        print('S', end='')
    else:                        # dots
        print('.', end='')

print()
# ///////////
width = 60

for i in range(width):
    if i == 4:                    # :
        print(':', end='')
    elif 5 <= i <= 6:             # SS
        print('S', end='')
    elif 7 <= i <= 10:            # ::::
        print(':', end='')
    elif 11 <= i <= 12:           # SS
        print('S', end='')
    elif i == 13:                 # #
        print('#', end='')
    elif 14 <= i <= 16:           # @@@
        print('@', end='')
    elif 17 <= i <= 18:           # ##
        print('#', end='')
    elif 19 <= i <= 20:           # @@
        print('@', end='')
    elif 21 <= i <= 25:           # #####
        print('#', end='')
    elif 26 <= i <= 27:           # @@
        print('@', end='')
    elif 28 <= i <= 29:           # ##
        print('#', end='')
    elif i == 30:                 # @
        print('@', end='')
    elif 31 <= i <= 33:           # ###
        print('#', end='')
    elif 34 <= i <= 35:           # @@
        print('@', end='')
    elif 36 <= i <= 37:           # ##
        print('#', end='')
    elif 38 <= i <= 43:           # @@@@@@
        print('@', end='')
    elif 44 <= i <= 48:           # #####
        print('#', end='')
    elif i == 49:                 # S
        print('S', end='')
    else:                         # dots
        print('.', end='')

print()
# ////////////////
width = 60

for i in range(width):
    if i == 3:                    # :
        print(':', end='')
    elif 4 <= i <= 6:             # SSS
        print('S', end='')
    elif i == 7:                  # :
        print(':', end='')
    elif i == 8:                  # S
        print('S', end='')
    elif 9 <= i <= 11:            # :::
        print(':', end='')
    elif 12 <= i <= 13:           # SS
        print('S', end='')
    elif i == 14:                 # #
        print('#', end='')
    elif 15 <= i <= 17:           # @@@
        print('@', end='')
    elif i == 18:                 # #
        print('#', end='')
    elif 19 <= i <= 21:           # @@@
        print('@', end='')
    elif 22 <= i <= 26:           # #####
        print('#', end='')
    elif 27 <= i <= 29:           # @@@
        print('@', end='')
    elif 30 <= i <= 39:           # ##########
        print('#', end='')
    elif 40 <= i <= 43:           # @@@@
        print('@', end='')
    elif 44 <= i <= 48:           # #####
        print('#', end='')
    elif i == 49:                 # S
        print('S', end='')
    elif i == 50:                 # :
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()
# /////////
width = 60

for i in range(width):
    if 0 <= i <= 3:               # ::::
        print(':', end='')
    elif 4 <= i <= 6:             # SSS
        print('S', end='')
    elif 7 <= i <= 8:             # ::
        print(':', end='')
    elif 9 <= i <= 14:            # SSSSSS
        print('S', end='')
    elif i == 15:                 # #
        print('#', end='')
    elif 16 <= i <= 23:           # @@@@@@@@
        print('@', end='')
    elif 24 <= i <= 27:           # ####
        print('#', end='')
    elif 28 <= i <= 30:           # @@@
        print('@', end='')
    elif 31 <= i <= 40:           # ##########
        print('#', end='')
    elif 41 <= i <= 43:           # @@@
        print('@', end='')
    elif 44 <= i <= 49:           # ######
        print('#', end='')
    elif i == 50:                 # S
        print('S', end='')
    elif 51 <= i <= 57:           # .......
        print('.', end='')
    elif 58 <= i <= 59:           # ::
        print(':', end='')
    else:
        print('.', end='')

print()
# /////////////
width = 60

for i in range(width):
    if i == 3:                    # :
        print(':', end='')
    elif 4 <= i <= 6:             # SSS
        print('S', end='')
    elif 7 <= i <= 13:            # :::::::
        print(':', end='')
    elif 14 <= i <= 15:           # SS
        print('S', end='')
    elif i == 16:                 # #
        print('#', end='')
    elif 17 <= i <= 27:           # @@@@@@@@@@@
        print('@', end='')
    elif 28 <= i <= 29:           # ##
        print('#', end='')
    elif 30 <= i <= 31:           # @@
        print('@', end='')
    elif 32 <= i <= 41:           # ##########
        print('#', end='')
    elif 42 <= i <= 43:           # @@
        print('@', end='')
    elif 44 <= i <= 50:           # #######
        print('#', end='')
    elif i == 51:                 # :
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()
# /////////////
width = 60

for i in range(width):
    if 3 == i:                    # S
        print('S', end='')
    elif i == 4:                  # #
        print('#', end='')
    elif 5 <= i <= 6:             # SS
        print('S', end='')
    elif 7 <= i <= 14:            # ::::::::
        print(':', end='')
    elif 15 <= i <= 16:           # SS
        print('S', end='')
    elif i == 17:                 # #
        print('#', end='')
    elif 18 <= i <= 29:           # @@@@@@@@@@@@
        print('@', end='')
    elif i == 30:                 # #
        print('#', end='')
    elif 31 <= i <= 33:           # @@@
        print('@', end='')
    elif 34 <= i <= 44:           # ###########
        print('#', end='')
    elif 45 <= i <= 46:           # @@
        print('@', end='')
    elif 47 <= i <= 50:           # ####
        print('#', end='')
    elif i == 51:                 # S
        print('S', end='')
    else:                         # dots
        print('.', end='')

print()
# ////////
width = 60

for i in range(width):
    if i == 3:                   # S
        print('S', end='')
    elif i == 4:                 # #
        print('#', end='')
    elif 5 <= i <= 7:            # SSS
        print('S', end='')
    elif i == 8:                 # :
        print(':', end='')
    elif i == 9:                 # S
        print('S', end='')
    elif 10 <= i <= 15:          # ::::::
        print(':', end='')
    elif i == 16:                # S
        print('S', end='')
    elif 17 <= i <= 18:          # ##
        print('#', end='')
    elif 19 <= i <= 26:          # @@@@@@@@
        print('@', end='')
    elif i == 27:                # #
        print('#', end='')
    elif 28 <= i <= 34:          # @@@@@@@
        print('@', end='')
    elif 35 <= i <= 45:          # ###########
        print('#', end='')
    elif i == 46:                # @
        print('@', end='')
    elif 47 <= i <= 51:          # #####
        print('#', end='')
    elif i == 52:                # :
        print(':', end='')
    else:                        # dots
        print('.', end='')

print()
# //////////
width = 60

for i in range(width):
    if i == 3:                   # :
        print(':', end='')
    elif i == 4:                 # #
        print('#', end='')
    elif 5 <= i <= 8:            # SSSS
        print('S', end='')
    elif i == 9:                 # :
        print(':', end='')
    elif i == 10:                # S
        print('S', end='')
    elif 11 <= i <= 16:          # ::::::
        print(':', end='')
    elif i == 17:                # S
        print('S', end='')
    elif i == 18:                # #
        print('#', end='')
    elif 19 <= i <= 28:          # @@@@@@@@@@
        print('@', end='')
    elif i == 29:                # #
        print('#', end='')
    elif 30 <= i <= 37:          # @@@@@@@@
        print('@', end='')
    elif 38 <= i <= 53:          # ##############
        print('#', end='')
    elif i == 54:                # S
        print('S', end='')
    else:                        # dots
        print('.', end='')

print()
# ///////////////
width = 60

for i in range(width):
    if 2 <= i <= 3:               # ::
        print(':', end='')
    elif 4 <= i <= 5:             # ##
        print('#', end='')
    elif 6 <= i <= 8:             # SSS
        print('S', end='')
    elif i == 9:                  # :
        print(':', end='')
    elif i == 10:                 # S
        print('S', end='')
    elif 11 <= i <= 16:           # ::::::
        print(':', end='')
    elif i == 17:                 # S
        print('S', end='')
    elif 18 <= i <= 20:           # @@@
        print('@', end='')
    elif i == 21:                 # #
        print('#', end='')
    elif 22 <= i <= 43:           # @@@@@@@@@@@@@@@@@@
        print('@', end='')
    elif 44 <= i <= 55:           # ##########
        print('#', end='')
    elif i == 56:                 # @
        print('@', end='')
    elif i == 57:                 # S
        print('S', end='')
    else:                         # dots
        print('.', end='')

print()
# //////////////////////
width = 60

for i in range(width):
    if 0 <= i <= 3:               # ::::
        print(':', end='')
    elif i == 4:                  # S
        print('S', end='')
    elif 5 <= i <= 6:             # ##
        print('#', end='')
    elif 7 <= i <= 9:             # SSS
        print('S', end='')
    elif 10 <= i <= 17:           # ::::::::
        print(':', end='')
    elif i == 18:                 # S
        print('S', end='')
    elif i == 19:                 # #
        print('#', end='')
    elif 20 <= i <= 55:           # @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
        print('@', end='')
    elif i == 56:                 # #
        print('#', end='')
    elif 57 <= i <= 59:           # ::: 
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()
# ///////////
width = 60

for i in range(width):
    if 2 <= i <= 3:               # ::
        print(':', end='')
    elif i == 4:                  # S
        print('S', end='')
    elif 5 <= i <= 6:             # ##
        print('#', end='')
    elif 7 <= i <= 9:             # SSS
        print('S', end='')
    elif 10 <= i <= 17:           # ::::::::
        print(':', end='')
    elif 18 <= i <= 19:           # SS
        print('S', end='')
    elif i == 20:                 # #
        print('#', end='')
    elif 21 <= i <= 25:           # @@@@@
        print('@', end='')
    elif 26 <= i <= 28:           # ###
        print('#', end='')
    elif 29 <= i <= 55:           # @@@@@@@@@@@@@@@@@@@@@@@
        print('@', end='')
    elif i == 56:                 # #
        print('#', end='')
    else:                         # dots
        print('.', end='')

print()
# ///////////
width = 60

for i in range(width):
    if 3 <= i <= 4:               # ::
        print(':', end='')
    elif 5 <= i <= 7:             # ###
        print('#', end='')
    elif 8 <= i <= 10:            # SSS
        print('S', end='')
    elif 11 <= i <= 19:           # :::::::::
        print(':', end='')
    elif 20 <= i <= 21:           # SS
        print('S', end='')
    elif 22 <= i <= 23:           # ##
        print('#', end='')
    elif i == 24:                 # @
        print('@', end='')
    elif 25 <= i <= 26:           # ##
        print('#', end='')
    elif 27 <= i <= 29:           # SSS
        print('S', end='')
    elif i == 30:                 # #
        print('#', end='')
    elif i == 31:                 # @
        print('@', end='')
    elif i == 32:                 # #
        print('#', end='')
    elif 33 <= i <= 54:           # @@@@@@@@@@@@@@@@@@@@
        print('@', end='')
    elif i == 55:                 # #
        print('#', end='')
    elif i == 56:                 # :
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()
# ////////////
width = 60

for i in range(width):
    if 3 == i:                   # :
        print(':', end='')
    elif i == 4:                 # S
        print('S', end='')
    elif 5 <= i <= 8:            # ####
        print('#', end='')
    elif 9 <= i <= 10:           # SS
        print('S', end='')
    elif 11 <= i <= 19:          # ::::::::: 
        print(':', end='')
    elif 20 <= i <= 23:          # SSSS
        print('S', end='')
    elif 24 <= i <= 25:          # ::
        print(':', end='')
    elif 26 <= i <= 27:          # SS
        print('S', end='')
    elif 28 <= i <= 29:          # ##
        print('#', end='')
    elif i == 30:                # S
        print('S', end='')
    elif i == 31:                # #
        print('#', end='')
    elif 32 <= i <= 49:          # @@@@@@@@@@@@@@@@
        print('@', end='')
    elif i == 50:                # #
        print('#', end='')
    elif i == 51:                # S
        print('S', end='')
    else:                        # dots
        print('.', end='')

print()
# //////////////////
width = 60

for i in range(width):
    if 4 == i:                   # :
        print(':', end='')
    elif i == 5:                 # S
        print('S', end='')
    elif 6 <= i <= 10:           # #####
        print('#', end='')
    elif 11 <= i <= 14:          # SSSS
        print('S', end='')
    elif 15 <= i <= 17:          # :::
        print(':', end='')
    elif 18 <= i <= 22:          # SSSSS
        print('S', end='')
    elif i == 23:                # #
        print('#', end='')
    elif 24 <= i <= 25:          # SS
        print('S', end='')
    elif 26 <= i <= 27:          # ::
        print(':', end='')
    elif 28 <= i <= 29:          # SS
        print('S', end='')
    elif i == 30:                # #
        print('#', end='')
    elif 31 <= i <= 34:          # ####
        print('#', end='')
    elif 35 <= i <= 46:          # @@@@@@@@@@@@
        print('@', end='')
    elif i == 47:                # #
        print('#', end='')
    elif i == 48:                # S
        print('S', end='')
    elif i == 49:                # :
        print(':', end='')
    else:                        # dots
        print('.', end='')

print()
# /////////////////////////
width = 60

for i in range(width):
    if 0 <= i <= 4:               # ::::: 
        print(':', end='')
    elif i == 5:                  # S
        print('S', end='')
    elif 6 <= i <= 11:            # ######
        print('#', end='')
    elif 12 <= i <= 18:           # SSSSSSS
        print('S', end='')
    elif 19 <= i <= 20:           # ::
        print(':', end='')
    elif 21 <= i <= 31:           # SSSSSSSSSSS
        print('S', end='')
    elif 32 <= i <= 40:           # #########
        print('#', end='')
    elif 41 <= i <= 50:           # @@@@@@@@@@
        print('@', end='')
    elif i == 51:                 # #
        print('#', end='')
    elif i == 52:                 # S
        print('S', end='')
    elif i == 53:                 # :
        print(':', end='')
    elif i == 54:                 # .
        print('.', end='')
    elif 55 <= i <= 57:            # :::
        print(':', end='')
    elif i == 58:                 # .
        print('.', end='')
    else:                         # remaining dots
        print('.', end='')

print()
# /////////////////////////////
width = 60

for i in range(width):
    if 0 <= i <= 4:               # ::::: 
        print(':', end='')
    elif 5 <= i <= 11:            # #######
        print('#', end='')
    elif 12 <= i <= 19:           # SSSSSSSS
        print('S', end='')
    elif 20 <= i <= 22:           # :::
        print(':', end='')
    elif 23 <= i <= 25:           # SSS
        print('S', end='')
    elif i == 26:                 # #
        print('#', end='')
    elif 27 <= i <= 29:           # SSS
        print('S', end='')
    elif 30 <= i <= 37:           # ########
        print('#', end='')
    elif 38 <= i <= 39:           # SS
        print('S', end='')
    elif 40 <= i <= 49:           # @@@@@@@@@@
        print('@', end='')
    elif i == 50:                 # #
        print('#', end='')
    elif 51 <= i <= 52:           # SS
        print('S', end='')
    elif 53 <= i <= 59:           # :::::::
        print(':', end='')
    else:
        print('.', end='')

print()
# /////////////////////////////////
width = 60

for i in range(width):
    if 4 <= i <= 7:               # ....
        print('.', end='')
    elif i == 8:                  # :
        print(':', end='')
    elif 9 <= i <= 14:            # ######
        print('#', end='')
    elif i == 15:                 # @
        print('@', end='')
    elif i == 16:                 # #
        print('#', end='')
    elif 17 <= i <= 39:           # SSSSSSSSSSSSSSSSSSS
        print('S', end='')
    elif i == 40:                 # #
        print('#', end='')
    elif i == 41:                 # SS
        print('S', end='')
    elif i == 42:                 # #
        print('#', end='')
    elif i == 43:                 # S
        print('S', end='')
    elif i == 44:                 # ##
        print('#', end='')
    elif 45 <= i <= 46:           # S
        print('S', end='')
    elif 47 <= i <= 56:           # @@@@@@@@@@
        print('@', end='')
    elif i == 57:                 # #
        print('#', end='')
    elif i == 58:                 # SS
        print('S', end='')
    elif i == 59:                 # :
        print(':', end='')
    else:
        print('.', end='')

print()
# //////////////////////////////
width = 60

for i in range(width):
    if 4 <= i <= 7:               # ....
        print('.', end='')
    elif i == 8:                  # :
        print(':', end='')
    elif i == 9:                  # S
        print('S', end='')
    elif 10 <= i <= 14:           # #####
        print('#', end='')
    elif 15 <= i <= 16:           # @@
        print('@', end='')
    elif i == 17:                 # #
        print('#', end='')
    elif 18 <= i <= 39:           # SSSSSSSSSSSSSSSSSSS
        print('S', end='')
    elif 40 <= i <= 41:           # ##
        print('#', end='')
    elif i == 42:                 # S
        print('S', end='')
    elif i == 43:                 # ##
        print('#', end='')
    elif 44 <= i <= 47:           # SSSS
        print('S', end='')
    elif 48 <= i <= 58:           # @@@@@@@@@@@
        print('@', end='')
    elif 59 <= i <= 60:           # ##
        print('#', end='')
    elif i == 61:                 # S
        print('S', end='')
    elif i == 62:                 # :
        print(':', end='')
    elif i == 63:                 # .
        print('.', end='')
    else:                         # remaining dots
        print('.', end='')

print()
# ////////////////////////////
width = 60

for i in range(width):
    if 4 <= i <= 7:               # ....
        print('.', end='')
    elif i == 8:                  # :
        print(':', end='')
    elif 9 <= i <= 17:            # #########
        print('#', end='')
    elif 18 <= i <= 26:           # SSSSSSSSS
        print('S', end='')
    elif 27 <= i <= 34:           # ::::::::
        print(':', end='')
    elif 35 <= i <= 37:           # SSS
        print('S', end='')
    elif 38 <= i <= 43:           # ######
        print('#', end='')
    elif 44 <= i <= 54:           # @@@@@@@@@@@
        print('@', end='')
    elif i == 55:                 # #
        print('#', end='')
    elif 56 <= i <= 57:           # SS
        print('S', end='')
    elif 58 <= i <= 59:           # ::
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()
# ////////////////////////
width = 60

for i in range(width):
    if 4 <= i <= 7:               # ....
        print('.', end='')
    elif i == 8:                  # :
        print(':', end='')
    elif 9 <= i <= 20:            # ###########
        print('#', end='')
    elif 21 <= i <= 34:           # SSSSSSSSSSSSSS
        print('S', end='')
    elif 35 <= i <= 38:           # ::::
        print(':', end='')
    elif 39 <= i <= 44:           # SSSSSS
        print('S', end='')
    elif i == 45:                 # #
        print('#', end='')
    elif 46 <= i <= 56:           # @@@@@@@@@@@
        print('@', end='')
    elif i == 57:                 # #
        print('#', end='')
    elif 58 <= i <= 59:           # SS
        print('S', end='')
    elif i == 60:                 # :
        print(':', end='')
    else:                         # dots
        print('.', end='')

print()




















