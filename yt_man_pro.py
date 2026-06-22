import sqlite3

con = sqlite3.connect('youtube_videos.db')

cursor = con.cursor()

cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS VIDEOS(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            time TEXT NOT NULL         
    )
''')

def list_videos():
    cursor.execute("SELECT * FROM VIDEOS")
    for row in cursor.fetchall():
        print(row)

def add_videos(name,time):
    cursor.execute("INSERT INTO VIDEOS (name,time) VALUES (?, ?)",(name,time))
    con.commit()

def update_videos(video_id,new_name,new_time):
    cursor.execute("UPDATE VIDEOS SET name = ? ,time =? WHERE id= ?",(new_name,new_time,video_id))
    con.commit()

def delete_videos(video_id):
    cursor.execute("DELETE FROM VIDEOS WHERE id= ?",(video_id,))
    con.commit()

def main():
    while True:
        print("\n Youtube manager app with DB")
        print("1. List Videos")
        print("2. Add Videos")
        print("3. Update Videos")
        print("4. Delete Videos")
        print("5. Exit App")
        choice= input("enter your choice :")

        if choice == '1':
            list_videos()

        elif choice == '2':
           name = input("enter the video Name: ")
           time = input("enter the video time: ")
           add_videos(name ,time)

        elif choice == '3':
            video_id= input(" enter the video ID to update: ")
            name = input("enter the video Name")
            time = input("enter the video time")
            update_videos(video_id,name ,time)

        elif choice == '4':
            video_id= int(input(" enter the video ID to update: "))
            delete_videos(video_id)

        elif choice == '5':
            break;
        
        else:
            print("Invalid Choice")
    
    con.close()

if __name__ == "__main__":
    main()
