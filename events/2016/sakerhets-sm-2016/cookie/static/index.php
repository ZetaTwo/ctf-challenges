<?php

if(!isset($_COOKIE['cookiemonster'])) {
	setcookie('cookiemonster', '0');
}

?>

<!DOCTYPE html>
<!DOCTYPE html>
<html>
<head>
	<meta charset="utf8">
	<title>Mupparnas hemliga klubb</title>
</head>
<body>
<?php
if(isset($_COOKIE['cookiemonster']) && $_COOKIE['cookiemonster'] == 1) {
	?>
	<h1>Kakmonstrets sida</h1>
	<p>
	Hej! Välkommen till Kakmonstrets sida. Flaggan är: ballerina.<br>
	<img src="cookiemonster.png">
	</p>
	<?php
} else {
	?>
	<h1>Kermits sida</h1>
	<p>
	Hej! Välkommen till Kermits sida. Här är en fin bild på mig.<br>
	<img src="kermit.png">
	</p>
	<p>
	Kakmonstret har också en sida, men den är inte klar så den är hemlig.
	</p>
	<?php
}
?>
</body>
</html>