##### ​J1.2.79 SPEFilterByDataSource

##### J1.2.79 SPEFilterByDataSource

<div>

    // SPEFilterByDataSource()
    // =======================
    // Carry out filtering by data source.
    func SPEFilterByDataSource(optype : SPEOpType) => boolean
    begin
        // Filtering by Data Source
        var is_rejected_data_source : boolean = FALSE;
        if (IsFeatureImplemented(FEAT_SPE_FDS) && SPESampleDataSourceValid &&
             (optype IN {SPEOpType_Load, SPEOpType_LoadAtomic})) then
            let data_source : bits(16) = SPESampleDataSource;
            let index : integer        = UInt(data_source[5:0]);
            let is_ds : boolean        = PMSDSFR_EL1()[index] == ‘1’;
            if is_ds then PMUEvent(PMU_EVENT_SAMPLE_FEED_DS); end;
            if PMSFCR_EL1().FDS == ‘1’ then
                // Filtering by Data Source is enabled
                is_rejected_data_source = !is_ds;
            end;
        end;
        return is_rejected_data_source;
    end;

</div>
