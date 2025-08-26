CREATE TABLE posts(
    id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255),
    content TEXT
);

INSERT INTO posts(title,content)
    VALUES
    ("aaa","bbb"),
    ("ccc","ddd")
    ("markdownメモ","#
        aaaaa\n\nbbbbb\n\n##
        ccccc\n\n- apple\n- orange\n- jucie");