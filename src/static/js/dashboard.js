function get_active(path){
  if (path.match(/my-product/g)) {
    $('#myproductbtn').addClass('active');
  } else if (path.match(/donor/g)) {
    $('#donorbtn').addClass('active');
  } else if (path.match(/embryology/g)) {
    $('#embrbtn').addClass('active');
  } else if (path.match(/cryo/g)) {
    $('#cryobtn').addClass('active');
  } else if (path.match(/laboratory/g)) {
    $('#labbtn').addClass('active');
  }

}

$(document).ready(function() {
  get_active(window.location.pathname.split( '/' )[2]);
  $("#id_size").select2({placeholder: 'Select Size'})
  $("#id_color").select2({placeholder: 'Select Color'})
})

