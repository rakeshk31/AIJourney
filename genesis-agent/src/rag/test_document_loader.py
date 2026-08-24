from document_loader import DocumentLoader


loader = DocumentLoader()

content = loader.load(
    "src/Knowledge/genesis_guide.txt"
)

print("===== DOCUMENT CONTENT =====")
print(content)
print("============================")