from blog_writer import write_blog

topic = input("Enter topic: ")

blog = write_blog(topic)

print("\n======= GENERATED BLOG =======\n")
print(blog)