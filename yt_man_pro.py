import sqlite3

con = sqlite3.connect('youtube_videos.db')

cursor = con.cursor()

cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS VIDEOS(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            time TEXT NOT NULL ,
            category TEXT NOT NULL     
    )
''')

def list_videos():
    cursor.execute("SELECT * FROM VIDEOS")
    for row in cursor.fetchall():
        print(row)

def add_videos(name,time,category):
    cursor.execute("INSERT INTO VIDEOS (name,time,category) VALUES (?, ?, ?)",(name,time,category))
    con.commit()

def update_videos(video_id,new_name,new_time,category):
    cursor.execute("UPDATE VIDEOS SET name = ? ,time =? ,category= ? WHERE id= ?",(new_name,new_time,category,video_id))
    con.commit()

def delete_videos(video_id):
    cursor.execute("DELETE FROM VIDEOS WHERE id= ?",(video_id,))
    con.commit()

def search_videos(keyword):
    cursor.execute("SELECT * FROM VIDEOS WHERE name like ? " ,( '%' + keyword + '%',))
    rows=cursor.fetchall()
    for row in rows:
        print(row)

def sort_videos():
    print("\nSort By:")
    print("1. Name (A-Z)")
    print("2. Name (Z-A)")
    print("3. ID (Ascending)")
    print("4. ID (Descending)")

    ch=input("enter your choice : ")
     
    if ch == "1":
          cursor.execute("SELECT * FROM VIDEOS ORDER BY name ASC")
    elif ch == "2":
          cursor.execute("SELECT * FROM VIDEOS ORDER BY name DESC")
    elif ch == "3":
          cursor.execute("SELECT * FROM VIDEOS ORDER BY id ASC")
    elif ch == "4":
          cursor.execute("SELECT * FROM VIDEOS ORDER BY id DESC")
    else:
          print("Invalid Choice")
          return

    rows=cursor.fetchall()
    for row in rows:
        print(row)

def main():
    while True:
        print("\n Youtube manager app with DB")
        print("1. List Videos")
        print("2. Add Videos")
        print("3. Update Videos")
        print("4. Delete Videos")
        print("5. Exit App")
        print("6. Search Videos")
        print("7. Sort Videos")
        choice= input("enter your choice :")

        if choice == '1':
            list_videos()

        elif choice == '2':
           category=input("enter category: ")
           name = input("enter the video Name: ")
           time = input("enter the video time: ")
           add_videos(name ,time,category)

        elif choice == '3':
            video_id= input(" enter the video ID to update: ")
            name = input("enter the video Name: ")
            time = input("enter the video time: ")
            category=input("enter category: ")
            update_videos(video_id,name ,time,category)

        elif choice == '4':
            video_id= int(input(" enter the video ID to update: "))
            delete_videos(video_id)

        elif choice == '5':
            break;
        
        elif choice == '6':
            keyword=input("Enter video name to search : ")
            search_videos(keyword)

        elif choice == '7':
            sort_videos()

        else:
            print("Invalid Choice")
    
    con.close()

if __name__ == "__main__":
    main()
