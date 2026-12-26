$(function () {
    $('.tree ul').hide();
    $('.tree>ul').show();
    $('.tree ul.active').show();
    $('.tree li').on('click', function (e) {
        var children = $(this).find('> ul');
        if (children.is(":visible")) children.hide('fast').removeClass('active');
        else children.show('fast').addClass('active');
        e.stopPropagation();
    });
});
