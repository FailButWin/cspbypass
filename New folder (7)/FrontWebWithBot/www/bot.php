<?php

if (!isset($_POST['visit'])) {
    http_response_code(400);
    echo "Нет маршрута, бро=)";
    exit;
}

$text = $_POST['visit'];
$pattern = '/^\/[a-zA-Z0-9\/?&<>":;\'%_ =.\-\!@]*$/';

if (preg_match($pattern, $text)) {
    $path = base64_encode($text);
    $command = 'python3 ' . '/opt/supbot/bot.py ' . escapeshellarg($path);
    $result = system($command);
    echo "OK";
} else {
    http_response_code(400);
    echo "Плохой маршрут =)";
}
?>
