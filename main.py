MUSIC_DATA="Music.txt"
USER_DATA="Users.txt"


def file_input(music_file, user_file):
    # read the music file and split each line into a list
    with open (music_file) as file:
        music_table=[]
        for line in file:
            # lowercase everything, strip newlines, split by ;
            music_table.append(line.lower().strip().split(";"))
        user_table=[]
        
    # read the user file in the same way
    with open (user_file) as file:
        for line in file:
            user_table.append(line.lower().strip().split(";"))
            
    # send both tables to the organizer
    organizer(music_table, user_table)
    
    
       
def organizer(music, users):
    output_dict={}  
    while True:     
        
        # temporary variables
        user_name, user_preff_1, user_preff_2="", "", ""
        
        # loop through each user
        for i in range(len(users)):
            user_name=users[i][0]      
            user_preff_1=users[i][1]   
            user_preff_2=users[i][2]   
            
            # loop through all the songs
            for m in range(len(music)):
                
                # if at least one of user's preferences matches the song genres
                if user_preff_1 in music[m] or user_preff_2 in music[m]:
                    
                    # if this is the first time we see this user
                    if user_name not in output_dict:
                        output_dict[user_name] = []  # make a list for them
                    
                    # add the song to the user's list
                    output_dict[user_name].append(
                        music[m][0] + "  by  " + music[m][1]
                    )

        break   
    display(output_dict)
                            
                        
            
    

    # just print the dictionary 
def display(output_dict):
    for user, songs in output_dict.items():
        print(f"User: {user}")
        print("Songs:")
        for song in songs:
            print("  -", song)
        print("Number of songs =", len(songs))
        print("\n")

    
    
def main():
    file_input(MUSIC_DATA, USER_DATA)
    
    
if __name__=="__main__":
    main()
