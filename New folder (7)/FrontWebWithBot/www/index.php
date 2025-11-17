<!doctype html>
<html lang="ru" class="h-100">
<head>
    <meta charset="utf-8">
    <title>Main page</title>
    <link rel="canonical" href="https://getbootstrap.su/docs/5.0/examples/sticky-footer-navbar/">
    <meta name="theme-color" content="#7952b3">
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/css/bootstrap.min.css" integrity="sha384-Gn5384xqQ1aoWXA+058RXPxPg6fy4IWvTNh0E263XmFcJlSAwiGgFAW/dAiS6JXm" crossorigin="anonymous">
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/js/bootstrap.min.js" integrity="sha384-JZR6Spejh4U02d8jOt6vLEHfe/JQGiRRSQQxSfFWpi1MquVdAyjUar5+76PVCmYl" crossorigin="anonymous"></script>
    <style>
        .bd-placeholder-img {
            font-size: 1.125rem;
            text-anchor: middle;
            -webkit-user-select: none;
            -moz-user-select: none;
            user-select: none;
        }

        @media (min-width: 768px) {
            .bd-placeholder-img-lg {
                font-size: 3.5rem;
            }
        }

        body {
            background: linear-gradient(to bottom,#ff9a9e,#f6d365,#fda085);
        }
    </style>
    <link href="sticky-footer-navbar.css" rel="stylesheet">
</head>
<body class="d-flex flex-column h-100">
<main class="flex-shrink-0">
    <div class="container" style="display: block;margin-bottom: auto;margin-top: 12%; text-align: center;">
        <h1 class="mt-5">Куда отправиться боту?</h1>
        Бот погуляет по внутренниму вебу и потыкает всякие формочки
        <br>
        <p><form action="/bot.php" method="POST" enctype="application/x-www-form-urlencoded" class="d-flex" id="asd2" style="margin-left: auto; margin-right: 0;">
            <input class="form-control me-2" id="uniqueID" type="text" placeholder="/some/example" aria-label="Поиск" name="visit">
            <br>
            <button class="btn btn-dark" form="asd2" type="submit">Отправить</button>
        </form>
        <p>
    </div>
</main>
</body>
</html>