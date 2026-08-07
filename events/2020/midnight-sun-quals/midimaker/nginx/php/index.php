<?php
if(isset($_FILES['input'])){
    if($_FILES['input']['size'] > 4000000){
        die("too big wav :/");
    }
    $infile = $_FILES['input']['tmp_name'];
    $outfile = $_FILES['input']['tmp_name'].".out";
    shell_exec("/var/files/binaries/converter.bin '$infile' '$outfile'");

    header('Content-Type: audio/midi');
    header('Content-Disposition: attachment; filename="converted.mid"');
    echo file_get_contents($outfile);
    unlink($outfile);
    exit();
}
?>

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" user-scalable="no" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.7/css/bootstrap.css" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/mdbootstrap/4.3.0/css/mdb.min.css" />
    <link rel="stylesheet" href="/static/index.css" />
    <style>

        </style>
</head>

<body>
    <div class="fullscreen-bg">
        <video loop muted autoplay class="fullscreen-bg__video">
            <source src="https://media.tenor.com/videos/d9b21eb5aa7d2f0042faa0fdbaf2013e/mp4" type="video/mp4">
        </video>
    </div>
    <div class="container">
        <div class="row main">
            <div class="form-header header">
                <h1 class="text-center">The sound of sploit</h1>
            </div>
            <div class="main-content">
                <div class="row" id="container">
                    <hr>
		    <h4 class="text-center black-text">Upload your WAV to get a real music file!</h4>
                    <p>Note that at the moment we only support 16 bit, mono WAV files.</p>
                </div>
                <form method="post" id="form" action="/" enctype="multipart/form-data">
                    <div class="input-group ">
                        <span class="input-group-addon">
                            <label class="btn btn-elegant" style="width: 50%">
                                <span class="glyphicon glyphicon-paperclip" aria-hidden="true">
                                <input onchange="form.submit()" class="d-none" name="input" type="file" style="display: none;"/>
                            </label>
                        </span>
                    </div>
                </form>
            </div>
        </div>
</body>

</html>
