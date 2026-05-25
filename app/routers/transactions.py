from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from .. import models, schemas, security, database

router = APIRouter(prefix="/transactions", tags=["transactions"])

async def get_user_account(user_id: int, db: AsyncSession):
    result = await db.execute(
        select(models.Account).where(models.Account.user_id == user_id)
    )
    return result.scalars().first()

@router.post("/deposit", response_model=schemas.TransactionResponse)
async def deposit(
    transaction_data: schemas.TransactionCreate,
    current_user: models.User = Depends(security.get_current_user),
    db: AsyncSession = Depends(database.get_db)
):
    account = await get_user_account(current_user.id, db)
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    # Atualizar saldo
    account.balance += transaction_data.amount
    
    # Registrar transação
    new_transaction = models.Transaction(
        amount=transaction_data.amount,
        type="deposit",
        account_id=account.id
    )
    db.add(new_transaction)
    await db.commit()
    await db.refresh(new_transaction)
    return new_transaction

@router.post("/withdraw", response_model=schemas.TransactionResponse)
async def withdraw(
    transaction_data: schemas.TransactionCreate,
    current_user: models.User = Depends(security.get_current_user),
    db: AsyncSession = Depends(database.get_db)
):
    account = await get_user_account(current_user.id, db)
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    # Validar saldo
    if account.balance < transaction_data.amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Saldo insuficiente para realizar o saque"
        )
    
    # Atualizar saldo
    account.balance -= transaction_data.amount
    
    # Registrar transação
    new_transaction = models.Transaction(
        amount=transaction_data.amount,
        type="withdrawal",
        account_id=account.id
    )
    db.add(new_transaction)
    await db.commit()
    await db.refresh(new_transaction)
    return new_transaction
