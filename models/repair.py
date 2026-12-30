# HTTPException HTTP 오류 응답 발생시키는 FastAPI 클래스
from fastapi import FastAPI, HTTPException
# Pydantic의 데이터 검증 기능을 제공하는 기본 클래스
from pydantic import BaseModel, Field
# 열거형(Enumerator) Enum 파이썬 표준 라이브러리
from enum import Enum

class Device(str, Enum):
  phone = "phone"
  laptop = "laptop"
  tablet = "tablet"

class RepairStatus(Enum):
  received = "received"
  repairing = "repairing"
  done = "done"

class Repair(BaseModel):
  id: int
  customer: str
  contact: str
  device: Device
  symptom: str
  status: RepairStatus
  part_price: int

class RepairOut(BaseModel):
  id: int
  customer: str
  device: Device
  symptom: str
  status: RepairStatus


class Bill(BaseModel):
  id: int
  device: Device
  total: int


prod_repairs: dict[int, Repair] = {}

