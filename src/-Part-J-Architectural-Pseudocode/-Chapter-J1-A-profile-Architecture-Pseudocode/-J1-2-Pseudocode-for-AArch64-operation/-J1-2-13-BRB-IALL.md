##### ​J1.2.13 BRB_IALL

##### J1.2.13 BRB_IALL

<div>

    // BRB_IALL()
    // ==========
    // Called to perform invalidation of branch records
    func BRB_IALL()
    begin
        let nbrberecords : integer = GetBRBENumRecords();
        for i = 0 to nbrberecords - 1 do
            BRBSRC_EL1(i) = Zeros{64};
            BRBTGT_EL1(i) = Zeros{64};
            BRBINF_EL1(i) = Zeros{64};
        end;
    end;

</div>
