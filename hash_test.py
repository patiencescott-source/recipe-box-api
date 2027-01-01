from werkzeug.security import generate_password_hash, check_password_hash

print("DEBUG: starting hash_test.py")

# pretend this is the password a user chose at registration
original_password = "test1234"

# this is what we'd store in users.password_hash
stored_hash = generate_password_hash(original_password)
print("STORED HASH:", stored_hash)

# now pretend these are login attempts (candidates)
correct_candidate = "test1234"
wrong_candidate = "wrongpassword"

print("Correct candidate result:",
      check_password_hash(stored_hash, correct_candidate))
print("Wrong candidate result:",
      check_password_hash(stored_hash, wrong_candidate))
