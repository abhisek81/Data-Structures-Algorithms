def is_palindrome(s):
  def isalphanum(c):
    if (ord('A') <= ord(c) <= ord('Z') or 
        ord('a') <= ord(c) <= ord('z') or 
        ord('0') <= ord(c) <= ord('9')):
      return True
    else:
      return False
  
  l = 0
  r = len(s) - 1

  while l < r:
    while l < r and not isalphanum(s[l]):
      l = l + 1
    while l < r and not isalphanum(s[r]):
      r = r - 1
    if s[l].lower() != s[r].lower():
      return False
    l = l + 1
    r = r - 1
  return True

print(is_palindrome("car*raC"))  # Output: True
