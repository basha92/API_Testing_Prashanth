#import pytest
import json
from utils.api_client import APIClient
import uuid

#@pytest.fixture(scope="module") - this client usage is replaced in conftest.
#def api_client():
    #return APIClient()

def test_get_users(api_client):
    response_get = api_client.get("users")
    get_data = response_get.json()
    print(json.dumps(get_data, indent=4))
    assert response_get.status_code == 200
    assert len(response_get.json()) > 0

def test_create_users(api_client):
    #1. create data to insert or add
    user_data = {
        'name': 'Prasanth',
        'username': 'qa user',
        'email':'test@gmail.com'
    }

    #2. send through post
    response_post = api_client.post("users", user_data)
    post_data = response_post.json()
    print(json.dumps(post_data, indent=4))

    #3.ensure the data is added
    assert response_post.status_code == 201

    #vaidation
    #assert response_post.json()['name'] == 'Prasanth'
    assert post_data["name"] == "Prasanth"
    assert post_data["username"] == "qa user"
    assert post_data["email"] == "test@gmail.com"
    assert "id" in post_data

    #getting the added user to confirm - this works with the actual api but for demo:
    #JSONPlaceholder is a demo API. It returns a simulated POST response, but doesn’t save the new user. 
    # So even with the f-string, a later GET may not find that user.
    #ID = response_post.json()['id']
    #response_new = api_client.get("users/ID")
    #new_data = response_new.json()
    #print(json.dumps(new_data, indent=4))
    #assert response_new.json()['name'] == 'Prasanth'

def test_update_users(api_client, load_test_data):
    #1. create data to insert or add
    #updated_data = {
        #'name': 'Prasanth K',
        #'username': 'qa user',
        #'email':'test@gmail.com'
   # }
   #1. loading the data from json file
   updated_data = load_test_data["new_user"].copy() #The .copy() lets you change the email without modifying the fixture’s shared data.

   #creating unique email for each test run
   unique_email = f"test_{uuid.uuid4().hex[:8]}@gmail.com"
   print(f"Unique email generated: {unique_email}")
   updated_data['email'] = unique_email
   
   #2. send through post
   response_put = api_client.put("users/1", updated_data) #need to specify which user is gettint updated
   put_data = response_put.json()
   print(json.dumps(put_data, indent=4))
   
   #3.ensure the data is added
   assert response_put.status_code == 200
   
   #vaidation
   #assert response_post.json()['name'] == 'Prasanth'
   assert put_data["name"] == "Prasanth K"
   assert put_data["username"] == "qa user"
   assert put_data["email"] == unique_email
   assert put_data["id"] == 1

def test_delete_users(api_client):
    response_delete = api_client.delete("users/1")
    delete_data = response_delete.json()
    print(json.dumps(delete_data, indent=4))
    assert response_delete.status_code == 200

