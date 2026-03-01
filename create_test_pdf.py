import fitz

doc = fitz.open()  # new empty PDF
page = doc.new_page()  # add a page
text = "Experienced Python Developer with strong background in Software Engineering, building REST APIs, and Docker. Familiar with AWS and CI/CD pipelines. Good team player."
page.insert_text(fitz.Point(50, 50), text, fontsize=12)
doc.save("test_resume.pdf")
print("test_resume.pdf created successfully.")
