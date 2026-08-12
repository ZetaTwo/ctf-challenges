<?php
if(isset($_GET['source'])) {
  highlight_file(__FILE__);
  die();
}

include "config.php";
$db = new SQLite3('db.sqlite');
$username = $_POST["username"];
$password = $_POST["password"];
$debug = $_POST["debug"];
$query = "SELECT * FROM users WHERE username='$username' AND password='$password'";
$result = $db->query($query);

if (intval($debug)) {
  echo "<pre>";
  echo "användarnamn: ", htmlspecialchars($username), "\n";
  echo "lösenord: ", htmlspecialchars($password), "\n";
  echo "SQL query: ", htmlspecialchars($query), "\n";
  if ($db->lastErrorCode() !== 0) {
    echo "SQL fel: ", htmlspecialchars($db->lastErrorMsg()), "\n";
  }
  echo "</pre>";
}

$row=$result->fetchArray();
if ($row == false) {
  echo "<h1>Inloggningen misslyckades.</h1>";
} else {
  echo "<h1>Inloggad!</h1>";
  echo "<p>Flaggan är: $FLAG</p>";
}

?>