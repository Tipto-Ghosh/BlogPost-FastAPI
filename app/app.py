from fastapi import FastAPI, HTTPException
from app.schema import PostCreate, PostResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to my FastAPI blog post app!"
    }

text_posts = {
    1: {
        "title": "My First Blog Post",
        "content": "Today I started building my first FastAPI application and learned how routing works."
    },
    2: {
        "title": "Learning Django",
        "content": "Django provides an ORM, authentication system, and admin panel out of the box."
    },
    3: {
        "title": "LeetCode Progress",
        "content": "Completed another week of solving daily coding challenges and practicing graph algorithms."
    },
    4: {
        "title": "Machine Learning Journey",
        "content": "Currently studying regression algorithms and implementing them from scratch in Python."
    },
    5: {
        "title": "Exploring LangGraph",
        "content": "Built a simple agent workflow using nodes, edges, and tool calling."
    }
}

@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[ : limit]
    return text_posts 

# get a indiviual post based on id
@app.get("/posts/{id}")
def get_post(id: int):
    # if id doesn't exists
    if id not in text_posts:
        raise HTTPException(
            status_code = 404,
            detail = f"Post not found with id: {id}."
        )
    return text_posts[id]


@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post_id = max(text_posts.keys()) + 1
    new_post = {
        "title": post.title,
        "content": post.content,
    } 
    text_posts[new_post_id] = new_post 
    return {}