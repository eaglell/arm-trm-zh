##### ​J1.4.705 Maximum

##### J1.4.705 Maximum

<div>

    // Maximum walk levels
    // ===================
    let MAX_WALK_LEVELS : integer{} = (if IsFeatureImplemented(FEAT_D128) then 6
                                       else (if IsFeatureImplemented(FEAT_LPA2) then 5
                                       else 4));

</div>
