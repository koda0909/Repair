
from fastapi import APIRouter, HTTPException
from models.repair import Device, Repair, RepairOut, RepairStatus, Bill

router = APIRouter(prefix="/repairs", tags=["수리 접수"])

repairs = [
    Repair(
        id=1,
        customer="김하늘",
        contact="010-0000-0001",
        device=Device.phone,
        symptom="화면이 깨졌어요",
        status=RepairStatus.done,
        part_price=80000,
    ),
    Repair(
        id=2,
        customer="이바다",
        contact="010-0000-0002",
        device=Device.laptop,
        symptom="전원이 안 켜져요",
        status=RepairStatus.repairing,
        part_price=120000,
    ),
    Repair(
        id=3,
        customer="박나무",
        contact="010-0000-0003",
        device=Device.tablet,
        symptom="충전이 안 돼요",
        status=RepairStatus.received,
        part_price=0,
    ),
    Repair(
        id=4,
        customer="최구름",
        contact="010-0000-0004",
        device=Device.laptop,
        symptom="키보드가 안 눌려요",
        status=RepairStatus.done,
        part_price=45000,
    ),
    Repair(
        id=5,
        customer="정별",
        contact="010-0000-0005",
        device=Device.phone,
        symptom="배터리가 빨리 닳아요",
        status=RepairStatus.received,
        part_price=0,
    ),
]


@router.get("", response_model=list[RepairOut])
def read_repairs():
    return repairs


@router.get("/status/{status}", response_model=list[RepairOut])
def read_repairs_by_status(status: RepairStatus) -> list[RepairOut]:
    return [
        repair
        for repair in repairs
        if repair.status == status
    ]


@router.get("/{repair_id}", summary="개별 수리 접수 조회")
def read_repair(repair_id: int) -> RepairOut:
    for repair in repairs:
        if repair.id == repair_id:
            return repair

    raise HTTPException(
        status_code=404,
        detail="99번 접수가 없어요"
    )


@router.get("/{repair_id}/bill")
def read_repair_bill(repair_id: int) -> Bill:
    # 1. 접수 번호 확인
    repair = next(
        (item for item in repairs if item.id == repair_id),
        None
    )

    if repair is None:
        raise HTTPException(
            status_code=404,
            detail="99번 접수가 없어요"
        )

    # 2. 수리 완료 여부 확인
    if repair.status != RepairStatus.done:
        raise HTTPException(
            status_code=400,
            detail="아직 수리가 끝나지 않았어요"
        )

    # 3. 기기별 작업비 설정
    labor_prices = {
        Device.phone: 20000,
        Device.laptop: 30000,
        Device.tablet: 25000,
    }

    # 4. 부품비 + 작업비
    total = repair.part_price + labor_prices[repair.device]

    # 5. 청구서 반환
    return Bill(
        id=repair.id,
        device=repair.device,
        total=total
    )
