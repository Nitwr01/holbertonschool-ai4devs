#!/usr/bin/python3
"""Add a tag to a list of tags and return the list."""


def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


if __name__ == "__main__":
    first_post = add_tag("python")
    second_post = add_tag("javascript")
    print("First post:", first_post)
    print("Second post:", second_post)
