file_categories = {
    ".jpg": "images",
    ".png": "images",
    ".pdf": "documents",
    ".docx": "documents",
    ".txt": "documents",
    ".xlsx": "documents",
    ".mp3": "music",
    ".mp4": "videos"
}
files = [
    "photo.jpg",
    "resume.pdf",
    "song.mp3",
    "video.mp4",
    "notes.txt"
]
for filename in files :
    extension = "." + filename.rsplit(".",1)[1]
    #print(filename , " -> " , extension)
    category = file_categories.get(extension , "other")
    print(filename , " -> " , category)

""" Starting value
filename = "photo.jpg"

Line 1 — Extract extension
extension = "." + filename.rsplit(".", 1)[1]
Result: .jpg

Line 2 — Find category
category = file_categories.get(extension, "others")
Result: images

Line 3 — Display result
print(filename, "->", category)
photo.jpg -> images"""