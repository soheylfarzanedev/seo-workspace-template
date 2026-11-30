<?php
// Run via WP-CLI: wp eval-file export_media_map.php > 13-media/MEDIA-MAP.csv
global $wpdb; $o=fopen("php://output","w"); $home=home_url();
fputcsv($o,["id","filename","url","mime","kb","width","height","title","alt","caption","parent_id","parent_title","used_in_posts","date"]);
foreach($wpdb->get_results("SELECT ID,post_title,post_excerpt,post_mime_type,post_parent,post_date FROM {$wpdb->posts} WHERE post_type='attachment' ORDER BY ID") as $r){
 $f=get_attached_file($r->ID); $m=wp_get_attachment_metadata($r->ID); $url=wp_get_attachment_url($r->ID);
 $stem=preg_replace('/\.[a-z0-9]+$/i','',basename($url));
 $like='%'.$wpdb->esc_like($stem).'%';
 $used=$wpdb->get_col($wpdb->prepare("SELECT DISTINCT p.ID FROM {$wpdb->posts} p WHERE p.post_type IN ('post','page','elementor_library') AND p.post_status IN ('publish','draft') AND (p.post_content LIKE %s OR p.ID IN (SELECT post_id FROM {$wpdb->postmeta} WHERE (meta_key='_elementor_data' AND meta_value LIKE %s) OR (meta_key='_thumbnail_id' AND meta_value=%d)))",$like,$like,$r->ID));
 fputcsv($o,[$r->ID,basename($url),str_replace($home,'',$url),$r->post_mime_type,$f&&file_exists($f)?round(filesize($f)/1024):'',$m['width']??'',$m['height']??'',$r->post_title,get_post_meta($r->ID,'_wp_attachment_image_alt',true),$r->post_excerpt,$r->post_parent,$r->post_parent?get_the_title($r->post_parent):'',implode(' ',$used),substr($r->post_date,0,10)]);
}
