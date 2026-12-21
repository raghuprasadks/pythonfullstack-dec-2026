
const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const name = document.getElementById("name").value;
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;

        try {
            const response = await fetch("/api/register", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ name, email, password })
            });

            const result = await response.json();

            document.getElementById("message").textContent =
                result.message;

            if (response.ok) {
                registerForm.reset();
            }
        } catch (error) {
            document.getElementById("message").textContent =
                "Unable to connect to the server.";
        }
    });
}


const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const email = document.getElementById("loginEmail").value;
        const password = document.getElementById("loginPassword").value;

        try {
            const response = await fetch("/api/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ email, password })
            });

            const result = await response.json();

            document.getElementById("loginMessage").textContent =
                result.message;

            if (response.ok) {
                window.location.href = result.redirect;
            }
        } catch (error) {
            document.getElementById("loginMessage").textContent =
                "Unable to connect to the server.";
        }
    });
}



const logoutButton = document.getElementById("logoutButton");

if (logoutButton) {
    logoutButton.addEventListener("click", async function() {
        try {
            const response = await fetch("/api/logout", {
                method: "POST"
            });

            const result = await response.json();

            if (response.ok) {
                window.location.replace(result.redirect);
            } else {
                document.getElementById("logoutMessage").textContent =
                    result.message || "Logout failed";
            }
        } catch (error) {
            document.getElementById("logoutMessage").textContent =
                "Unable to connect to the server.";
        }
    });
}



const bookForm = document.getElementById("bookForm");

if (bookForm) {
    bookForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const title = document.getElementById("bookTitle").value;
        const author = document.getElementById("bookAuthor").value;

        try {
            const response = await fetch("/api/books", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ title, author })
            });

            const result = await response.json();

            document.getElementById("bookMessage").textContent =
                result.message;

            if (response.ok) {
                bookForm.reset();
            }

        } catch (error) {
            document.getElementById("bookMessage").textContent =
                "Unable to connect to the server.";
        }
    });
}



async function loadBooks() {
    const bookList = document.getElementById("bookList");

    if (!bookList) {
        return;
    }

    try {
        const response = await fetch("/api/books");
        const books = await response.json();

        if (!response.ok) {
            bookList.textContent = books.message || "Unable to load books.";
            return;
        }

        bookList.innerHTML = "";

        if (books.length === 0) {
            bookList.textContent = "No books available.";
            return;
        }

        books.forEach(function(book) {
            const bookItem = document.createElement("p");

            bookItem.textContent =
                book.id + ". " + book.title + " by " + book.author;

            bookList.appendChild(bookItem);
        });

    } catch (error) {
        bookList.textContent = "Unable to connect to the server.";
    }
}

loadBooks();



async function loadBooks() {
    const bookList = document.getElementById("bookList");

    if (!bookList) {
        return;
    }

    try {
        const response = await fetch("/api/books");
        const books = await response.json();

        if (!response.ok) {
            bookList.textContent =
                books.message || "Unable to load books.";
            return;
        }

        bookList.innerHTML = "";

        if (books.length === 0) {
            bookList.textContent = "No books available.";
            return;
        }

        books.forEach(function(book) {
            const bookItem = document.createElement("p");

            const bookDetails = document.createElement("span");
            bookDetails.textContent =
                book.id + ". " + book.title + " by " + book.author;

            // Edit button
            const editButton = document.createElement("button");
            editButton.textContent = "Edit";

            editButton.addEventListener("click", async function() {
                const newTitle = prompt("Enter book title:", book.title);

                if (newTitle === null) {
                    return;
                }

                const newAuthor = prompt("Enter author name:", book.author);

                if (newAuthor === null) {
                    return;
                }

                if (!newTitle.trim() || !newAuthor.trim()) {
                    alert("Title and author are required.");
                    return;
                }

                try {
                    const updateResponse = await fetch(
                        "/api/books/" + book.id,
                        {
                            method: "PUT",
                            headers: {
                                "Content-Type": "application/json"
                            },
                            body: JSON.stringify({
                                title: newTitle.trim(),
                                author: newAuthor.trim()
                            })
                        }
                    );

                    const result = await updateResponse.json();

                    if (updateResponse.ok) {
                        alert(result.message);
                        loadBooks();
                    } else {
                        alert(result.message || "Unable to update book.");
                    }

                } catch (error) {
                    alert("Unable to connect to the server.");
                }
            });

            // Delete button
            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";

            deleteButton.addEventListener("click", async function() {
                if (!confirm("Are you sure you want to delete this book?")) {
                    return;
                }

                try {
                    const deleteResponse = await fetch(
                        "/api/books/" + book.id,
                        { method: "DELETE" }
                    );

                    const result = await deleteResponse.json();

                    if (deleteResponse.ok) {
                        loadBooks();
                    } else {
                        alert(result.message || "Unable to delete book.");
                    }

                } catch (error) {
                    alert("Unable to connect to the server.");
                }
            });

            bookItem.appendChild(bookDetails);
            bookItem.appendChild(document.createTextNode(" "));
            bookItem.appendChild(editButton);
            bookItem.appendChild(document.createTextNode(" "));
            bookItem.appendChild(deleteButton);

            bookList.appendChild(bookItem);
        });

    } catch (error) {
        bookList.textContent = "Unable to connect to the server.";
    }
}

loadBooks();


async function loadWelcomeMessage() {
    const welcomeMessage = document.getElementById("welcomeMessage");

    if (!welcomeMessage) {
        return;
    }

    try {
        const response = await fetch("/api/profile");
        const result = await response.json();

        if (response.ok) {
            welcomeMessage.textContent =
                "Welcome, " + result.name + "!";
        } else {
            welcomeMessage.textContent = result.message;
        }
    } catch (error) {
        welcomeMessage.textContent =
            "Unable to load user information.";
    }
}

loadWelcomeMessage();


