<?php
// wp eval-file export_content_inventory.php > 08-content/content-inventory.csv  (Polylang optional)
$q=new WP_Query(['post_type'=>['post','page'],'post_status'=>['publish','draft','pending','private'],'posts_per_page'=>-1,'lang'=>'','no_found_rows'=>true]);
$o=fopen('php://output','w'); fputcsv($o,['id','type','status','lang','date','slug','title','words','rm_focus_kw']);
foreach($q->posts as $p){ $t=trim(strip_tags($p->post_content));
 fputcsv($o,[$p->ID,$p->post_type,$p->post_status,function_exists('pll_get_post_language')?pll_get_post_language($p->ID):'',substr($p->post_date,0,10),$p->post_name,$p->post_title,$t===''?0:count(preg_split('/\s+/u',$t)),get_post_meta($p->ID,'rank_math_focus_keyword',true)]);}
