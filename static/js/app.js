function copyURL() {

    const copyText =
        document.getElementById('short-url');

    copyText.select();

    navigator.clipboard.writeText(
        copyText.value
    );

    alert('Copied!');
}

function openQR(imageURL) {

    window.open(
        imageURL,
        '_blank'
    );
}
