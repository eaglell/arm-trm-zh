##### ​J1.2.23 UpdateBranchRecordBuffer

##### J1.2.23 UpdateBranchRecordBuffer

<div>

    // UpdateBranchRecordBuffer()
    // ==========================
    // Add a new Branch record to the buffer.
    func UpdateBranchRecordBuffer(ccu : bit, cc : bits(14), branch_type : bits(6), el : bits(2),
                                  mispredict : bit, valid : bits(2),
                                  source_address : bits(64), target_address : bits(64))
    begin
        // Shift the Branch Records in the buffer
        let nbrberecords : integer = GetBRBENumRecords();
        for i = nbrberecords - 1 downto 1 do
            BRBSRC_EL1(i) = BRBSRC_EL1(i - 1);
            BRBTGT_EL1(i) = BRBTGT_EL1(i - 1);
            BRBINF_EL1(i) = BRBINF_EL1(i - 1);
        end;
        var brbinf_el1 : BRBINF_EL1_Type = Zeros{64};
        brbinf_el1.CCU   = ccu;
        brbinf_el1.CC    = cc;
        brbinf_el1.EL    = el;
        brbinf_el1.VALID = valid;
        brbinf_el1.MPRED = mispredict;
        brbinf_el1.TYPE  = branch_type;
        BRBINF_EL1(0) = brbinf_el1;
        BRBSRC_EL1(0) = source_address;
        BRBTGT_EL1(0) = target_address;
        return;
    end;

</div>
