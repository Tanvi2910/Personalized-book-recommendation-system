
function BookCover({ book, index }) {
  const [cover, setCover] = useState("");

  useEffect(() => {
    let active = true;

    async function loadCover() {
      try {
        const response = await fetch(
          `https://www.googleapis.com/books/v1/volumes?q=${encodeURIComponent(book.title)}&maxResults=1`
        );
        const data = await response.json();
        const image = data.items?.[0]?.volumeInfo?.imageLinks?.thumbnail;

        if (active && image) {
          setCover(image.replace("http://", "https://"));
        }
      } catch {
        // Keep the designed CSS cover as fallback.
      }
    }

    loadCover();
    return () => { active = false; };
  }, [book.title]);

  const genre = (book.genre || "").toLowerCase();
  const coverClass = genreStyles[genre] || genreStyles.default;

  return (
    <div className={`book-cover ${coverClass}`}>
      {cover ? (
        <img src={cover} alt={book.title} className="real-cover" />
      ) : (
        <>
          <span className="cover-edition">THE READING ROOM</span>
          <div className="cover-art">❧</div>
          <div className="cover-title">{book.title}</div>
          <span className="cover-genre">{book.genre || "General"}</span>
        </>
      )}
    </div>
  );
}
