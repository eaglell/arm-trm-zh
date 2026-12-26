##### ​J1.2.92 SPEMultiAccessSample

##### J1.2.92 SPEMultiAccessSample

<div>

    // SPEMultiAccessSample()
    // ======================
    // Called by instructions which make at least one store and one load access, where the configuration
    // of the operation type filter affects which access is sampled.
    func SPEMultiAccessSample() => boolean
    begin
        // If loads or stores are filtered out, the other should be recorded.
        // If neither or both are filtered out, pick one in an unbiased way.
        // Are loads allowed by filter?
        let loads_pass_filter : boolean  = PMSFCR_EL1().FT == ‘1’ && PMSFCR_EL1().TYPE.LD == ‘1’;
        // Are stores allowed by filter?
        let stores_pass_filter : boolean = PMSFCR_EL1().FT == ‘1’ && PMSFCR_EL1().TYPE.ST == ‘1’;
        var record_load : boolean;
        if loads_pass_filter && !stores_pass_filter then
            // Only loads pass filter
            record_load = TRUE;
        elsif !loads_pass_filter && stores_pass_filter then
            // Only stores pass filter
            record_load = FALSE;
        else
            // Both loads and stores pass the filter or neither pass the filter.
            // Pick between the load or the store access (pseudo-)randomly.
            record_load = SPEGetRandomBoolean();
        end;
        return record_load;
    end;

</div>
