##### ​J1.2.196 APASRecord

##### J1.2.196 APASRecord

<div>

    // APASRecord
    // ==========
    // Details related to an APAS operation.
    type APASRecord of record {
        pa : bits(NUM_PABITS),
        paspace : PASpace,
        target_attributes : bits(3)
    };

</div>
