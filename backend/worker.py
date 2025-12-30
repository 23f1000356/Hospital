from celery import Celery
from flask_caching import Cache
import sys
import os

cache = Cache()

def make_celery(app):
    celery = Celery(
        'Application Jobs',
        broker_url='redis://localhost:6379/1',
        result_backend='redis://localhost:6379/2',
        broker_connection_retry_on_startup=True,
        CELERY_TIMEZONE = "Asia/Kolkata"
    )
    
    # Windows-specific configuration
    if sys.platform == 'win32':
        celery.conf.update(
            task_always_eager=False,
            worker_pool='solo',  # Use solo pool for Windows compatibility
        )
    
    celery.conf.update(app.config)

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask

    return celery


celery = Celery(
    'Application Jobs',
    broker_url='redis://localhost:6379/1',
    result_backend='redis://localhost:6379/2',
    broker_connection_retry_on_startup=True,
    CELERY_TIMEZONE="Asia/Kolkata"
)
if sys.platform == 'win32':
    celery.conf.update(
        task_always_eager=False,
        worker_pool='solo',
    )

try:
    import run
   
    if hasattr(run, 'app') and run.app:
      
        old_beat_schedule = dict(getattr(celery.conf, 'beat_schedule', {}))
        old_tasks = dict(celery.tasks)
        
     
        new_celery = make_celery(run.app)
        
    
        for task_name, task in old_tasks.items():
            if not task_name.startswith('celery.'): 
                new_celery.tasks[task_name] = task
        
     
        if old_beat_schedule:
            new_celery.conf.beat_schedule.update(old_beat_schedule)
        
      
        celery = new_celery

        try:
            from run import setup_periodic_tasks
            setup_periodic_tasks(celery)
        except:
            pass  #If it fails, the schedules should already be copied
except (ImportError, AttributeError) as e:
    # If import fails, keep the minimal instance
    print(f"Warning: Could not fully import run module: {e}")
    print("Using minimal Celery instance. Tasks may not be registered.")
