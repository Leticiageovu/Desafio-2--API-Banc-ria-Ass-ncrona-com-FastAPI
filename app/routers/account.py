from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from .. import models, schemas, security, database

router = APIRouter(prefix="/account", tags=["account"])

@router.get("/statement", response_model=schemas.StatementResponse)
async def get_statement(
    current_user: models.User = Depends(security.get_current_user),
    db: AsyncSession = Depends(database.get_db)
):
    # Buscar conta com as transações carregadas
    result = await db.execute(
        select(models.Account)
        .where(models.Account.user_id == current_user.id)
        .options(selectinload(models.Account.transactions))
    )
    account = result.scalars().first()
    
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    return {
        "balance": account.balance,
        "transactions": account.transactions
    }
