##### ​J1.2.19 FilterBranchRecord

##### J1.2.19 FilterBranchRecord

<div>

    // FilterBranchRecord()
    // ====================
    // Returns TRUE if the branch record is not filtered out, FALSE otherwise.
    func FilterBranchRecord(br : BranchType, cond : boolean) => boolean
    begin
        case br of
            when BranchType_DIRCALL =>
                return BRBFCR_EL1().DIRCALL != BRBFCR_EL1().EnI;
            when BranchType_INDCALL =>
                return BRBFCR_EL1().INDCALL != BRBFCR_EL1().EnI;
            when BranchType_RET =>
                return BRBFCR_EL1().RTN != BRBFCR_EL1().EnI;
            when BranchType_DIR =>
                if cond then
                    return BRBFCR_EL1().CONDDIR != BRBFCR_EL1().EnI;
                else
                    return BRBFCR_EL1().DIRECT != BRBFCR_EL1().EnI;
                end;
            when BranchType_INDIR =>
                return BRBFCR_EL1().INDIRECT != BRBFCR_EL1().EnI;
            otherwise =>
                unreachable;
        end;
        return FALSE;
    end;

</div>
