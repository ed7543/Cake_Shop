# Cake Shop Management System
This is a Django-based web application for managing a cake shop. It allows bakers to add and manage cakes, while also providing administrative features for superusers. The system ensures proper permissions and constraints, making it easy to manage both cakes and bakers effectively.

## Features


### For All Users
View all available cakes on the homepage.
Each cake displays:
Name
Price
Weight
Description
Image
Baker who added it


### For Bakers
Add new cakes (with image upload).
Edit only the cakes they have added.
Constraints:
Maximum 10 cakes per baker.
Total price of all cakes per baker cannot exceed 10,000.
Cannot add a cake with a name that already exists.


### For Superusers (Admin Panel)
Add, edit, and delete bakers.
When deleting a baker, their cakes are randomly reassigned to other bakers.
View bakers with fewer than 5 cakes.
Full access to all cakes and bakers.


## Usage
Navigate to the homepage to see all available cakes.
Superusers can manage bakers and cakes through the Django admin panel.
Bakers can log in and add cakes, but can only edit or delete their own cakes.


## Technologies Used
Python 3.x
Django 4.x
Bootstrap 4.1.3 (frontend styling)
SQLite (default database, can be changed)


Notes
Images for cakes are stored in the media/cakes/ folder.
The project ensures proper permission handling for both bakers and superusers.
All constraints (maximum cakes, total price, unique cake names) are enforced in the admin panel.
