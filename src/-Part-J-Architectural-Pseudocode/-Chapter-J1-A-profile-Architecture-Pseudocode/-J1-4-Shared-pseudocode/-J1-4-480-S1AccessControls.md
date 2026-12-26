##### ​J1.4.480 S1AccessControls

##### J1.4.480 S1AccessControls

<div>

    // S1AccessControls
    // ================
    // Effective access controls defined by stage 1 translation
    type S1AccessControls of record {
        r : bit,                 // Stage 1 base read permission
        w : bit,                 // Stage 1 base write permission
        x : bit,                 // Stage 1 base execute permission
        gcs : bit,               // Stage 1 GCS permission
        overlay : boolean,       // Stage 1 FEAT_S1POE overlay applies
        or : bit,                // Stage 1 FEAT_S1POE overlay read permission
        ow : bit,                // Stage 1 FEAT_S1POE overlay write permission
        ox : bit,                // Stage 1 FEAT_S1POE overlay execute permission
        wxn : bit                // Stage 1 write permission implies execute-never
    };

</div>
