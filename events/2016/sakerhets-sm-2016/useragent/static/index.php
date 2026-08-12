<?php

?>

<!DOCTYPE html>
<!DOCTYPE html>
<html>
<head>
	<meta charset="utf-8">
	<title>Röda lagets bas</title>
</head>
<body>
<?php
if(isset($_SERVER['HTTP_USER_AGENT']) && (strstr($_SERVER['HTTP_USER_AGENT'], 'red') !== false || strstr($_SERVER['HTTP_USER_AGENT'], 'röd') !== false)  ) {
	?>
	<h1>Röda basen</h1>
	<p>
	Det här är det röda lagets hemliga bas. Det borde ligga massa hemligheter här men det enda som finns kvar är en lapp där det står: "Flaggan är villevessla".
	</p>
	<?php

} else {
	?>
	<h1>Hemlig ingång</h1>
	<p>
	Du tillhör inte det röda laget. Alla agenter i det röda laget färdas i ett fordon som tillhör det röda laget.
	</p>
	<?php
}
?>

</body>
</html>